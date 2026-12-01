// =============================================================================
//  Comunidade Game — Sensor de temperatura do território (NodeMCU ESP8266)
// =============================================================================
//
//  O que este programa faz, a cada INTERVALO_MINUTOS:
//    1. liga o Wi-Fi e acerta o relógio pela internet (NTP);
//    2. mede a temperatura três vezes e fica com o valor do meio (mediana);
//    3. guarda a medição com a hora em que ela aconteceu;
//    4. envia ao Backend API do Comunidade Game todas as medições guardadas,
//       da mais antiga para a mais nova;
//    5. desliga o Wi-Fi e dorme até a próxima medição.
//
//  Sem internet, as medições ficam guardadas (até 48) e seguem quando a rede
//  voltar: a plataforma vale a HORA DA MEDIÇÃO, não a hora do envio.
//
//  Você só precisa copiar include/config.exemplo.h para include/config.h e
//  preencher o Wi-Fi. Placa e bibliotecas já estão no platformio.ini.
// =============================================================================

#include <Arduino.h>
#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClientSecureBearSSL.h>
#include <coredecls.h>  // settimeofday_cb: avisa quando o NTP acertou o relógio
#include <sys/time.h>
#include <time.h>

#if __has_include("config.h")
  #include "config.h"
#else
  #error "Falta o include/config.h: copie include/config.exemplo.h para include/config.h e preencha."
#endif

#if defined(SENSOR_DS18B20)
  #include <OneWire.h>
  #include <DallasTemperature.h>
  OneWire barramento(PINO_DO_SENSOR);
  DallasTemperature sonda(&barramento);
#elif defined(SENSOR_DHT22) || defined(SENSOR_DHT11)
  #include <DHT.h>
  #if defined(SENSOR_DHT22)
    DHT dht(PINO_DO_SENSOR, DHT22);
    #define ESPERA_ENTRE_LEITURAS_MS 2200
  #else
    DHT dht(PINO_DO_SENSOR, DHT11);
    #define ESPERA_ENTRE_LEITURAS_MS 1200
  #endif
#else
  #error "Escolha um sensor em config.h (SENSOR_DS18B20, SENSOR_DHT22 ou SENSOR_DHT11)."
#endif

// --- Estado que sobrevive ao sono profundo -----------------------------------
//  O ESP8266 apaga a RAM e o relógio ao dormir. O que precisa continuar vai
//  para a memória RTC (512 bytes), conferida por CRC: se faltar energia, ela
//  volta com lixo, o CRC não bate e o estado recomeça do zero.
#define TAMANHO_DA_FILA 48
static const uint32_t MARCA_DO_ESTADO = 0xC6A1E5E1;

struct Medicao {
  uint32_t momento;  // segundos desde 1970, em UTC
  float valor;
};

struct Estado {
  uint32_t marca;
  uint32_t crc;
  uint32_t ciclos;
  uint32_t relogioAoAcordar;   // hora prevista para o fim do sono (0 = desconhecida)
  uint32_t ultimaSincronia;    // última vez que o NTP acertou o relógio
  uint32_t tamanhoDaFila;
  Medicao fila[TAMANHO_DA_FILA];
};
static_assert(sizeof(Estado) <= 512, "O estado não cabe na memória RTC do ESP8266.");

Estado estado;

// Relógio considerado certo a partir de 2024-01-01.
static const time_t RELOGIO_MINIMO = 1704067200;

// Dormindo, o relógio do ESP8266 erra alguns por cento. Sem acertar pela
// internet por mais que isso, a hora estimada deixa de valer e a medição é
// descartada em vez de ir com hora errada.
static const uint32_t HORAS_MAXIMAS_SEM_SINCRONIA = 12;

volatile bool ntpAcertou = false;

uint32_t calcularCrc(const uint8_t* dados, size_t tamanho) {
  uint32_t crc = 0xFFFFFFFF;
  for (size_t i = 0; i < tamanho; i++) {
    crc ^= dados[i];
    for (int b = 0; b < 8; b++) crc = (crc >> 1) ^ (0xEDB88320 & -(crc & 1));
  }
  return ~crc;
}

uint32_t crcDoEstado() {
  const uint8_t* inicio = reinterpret_cast<const uint8_t*>(&estado.ciclos);
  size_t tamanho = sizeof(Estado) - offsetof(Estado, ciclos);
  return calcularCrc(inicio, tamanho);
}

void carregarEstado() {
  ESP.rtcUserMemoryRead(0, reinterpret_cast<uint32_t*>(&estado), sizeof(Estado));
  if (estado.marca != MARCA_DO_ESTADO || estado.crc != crcDoEstado() ||
      estado.tamanhoDaFila > TAMANHO_DA_FILA) {
    Serial.println("Memória RTC vazia ou corrompida: começando do zero.");
    memset(&estado, 0, sizeof(Estado));
    estado.marca = MARCA_DO_ESTADO;
  }
}

void salvarEstado() {
  estado.crc = crcDoEstado();
  ESP.rtcUserMemoryWrite(0, reinterpret_cast<uint32_t*>(&estado), sizeof(Estado));
}

// --- LED de aviso ------------------------------------------------------------
void led(bool aceso) {
  digitalWrite(PINO_DO_LED, (aceso != LED_ACENDE_EM_BAIXO) ? HIGH : LOW);
}

void piscar(int vezes, int duracaoMs) {
  for (int i = 0; i < vezes; i++) {
    led(true);
    delay(duracaoMs);
    led(false);
    delay(duracaoMs);
  }
}

// --- Wi-Fi e relógio -----------------------------------------------------------
bool conectarWiFi() {
  WiFi.persistent(false);  // não regrava a flash a cada ciclo
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_NOME, WIFI_SENHA);
  Serial.printf("Conectando ao Wi-Fi \"%s\"", WIFI_NOME);
  unsigned long inicio = millis();
  while (WiFi.status() != WL_CONNECTED && millis() - inicio < 20000) {
    delay(500);
    Serial.print(".");
  }
  Serial.println();
  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("Sem Wi-Fi. Confira nome e senha em config.h e se a rede é 2,4 GHz.");
    return false;
  }
  Serial.printf("Conectado. Sinal: %d dBm\n", WiFi.RSSI());
  return true;
}

void desligarWiFi() {
  WiFi.disconnect(true);
  WiFi.mode(WIFI_OFF);
}

// Antes de tudo: o relógio volta da hora que deixamos prevista ao dormir.
void restaurarRelogioEstimado() {
  if (estado.relogioAoAcordar > RELOGIO_MINIMO) {
    struct timeval tv = {(time_t)estado.relogioAoAcordar, 0};
    settimeofday(&tv, nullptr);
  }
}

void acertarRelogio() {
  ntpAcertou = false;
  configTime(FUSO_HORARIO, "a.st1.ntp.br", "b.st1.ntp.br", "pool.ntp.org");
  unsigned long inicio = millis();
  while (!ntpAcertou && millis() - inicio < 10000) delay(100);
  if (!ntpAcertou) {
    Serial.println("Não consegui acertar o relógio pela internet.");
    return;
  }
  estado.ultimaSincronia = (uint32_t)time(nullptr);
  time_t agora = time(nullptr);
  struct tm local;
  localtime_r(&agora, &local);
  Serial.printf("Relógio acertado: %02d/%02d/%04d %02d:%02d\n", local.tm_mday,
                local.tm_mon + 1, local.tm_year + 1900, local.tm_hour, local.tm_min);
}

bool relogioConfiavel() {
  time_t agora = time(nullptr);
  if (agora < RELOGIO_MINIMO || estado.ultimaSincronia < RELOGIO_MINIMO) return false;
  return (uint32_t)agora - estado.ultimaSincronia <= HORAS_MAXIMAS_SEM_SINCRONIA * 3600UL;
}

// --- Leitura do sensor ---------------------------------------------------------
float lerUmaVez() {
#if defined(SENSOR_DS18B20)
  sonda.requestTemperatures();
  float t = sonda.getTempCByIndex(0);
  // -127 = sonda desligada; 85 = valor de partida, ainda sem medir de verdade.
  if (t == DEVICE_DISCONNECTED_C || t == 85.0f) return NAN;
  return t;
#else
  delay(ESPERA_ENTRE_LEITURAS_MS);
  return dht.readTemperature();
#endif
}

float medirTemperatura() {
  float v[3];
  int validas = 0;
  for (int i = 0; i < 3; i++) {
    float t = lerUmaVez();
    if (!isnan(t)) v[validas++] = t;
  }
  if (validas == 0) return NAN;
  // Mediana simples: ordena e pega o do meio.
  for (int i = 0; i < validas; i++)
    for (int j = i + 1; j < validas; j++)
      if (v[j] < v[i]) { float x = v[i]; v[i] = v[j]; v[j] = x; }
  return v[validas / 2];
}

// --- Fila ----------------------------------------------------------------------
void guardarNaFila(time_t momento, float valor) {
  if (estado.tamanhoDaFila == TAMANHO_DA_FILA) {
    // Fila cheia: descarta a mais antiga para caber a nova.
    for (uint32_t i = 1; i < TAMANHO_DA_FILA; i++) estado.fila[i - 1] = estado.fila[i];
    estado.tamanhoDaFila--;
    Serial.println("Fila cheia: a medição mais antiga foi descartada.");
  }
  estado.fila[estado.tamanhoDaFila++] = {(uint32_t)momento, valor};
}

void tirarDaFila() {
  for (uint32_t i = 1; i < estado.tamanhoDaFila; i++) estado.fila[i - 1] = estado.fila[i];
  estado.tamanhoDaFila--;
}

// --- Envio ao Backend API ------------------------------------------------------
String codificarParaFormulario(const char* texto) {
  String saida;
  const char* hex = "0123456789ABCDEF";
  for (const unsigned char* p = (const unsigned char*)texto; *p; p++) {
    if (isalnum(*p) || *p == '-' || *p == '_' || *p == '.' || *p == '~') {
      saida += (char)*p;
    } else {
      saida += '%';
      saida += hex[*p >> 4];
      saida += hex[*p & 0x0F];
    }
  }
  return saida;
}

String momentoEmTexto(uint32_t momento) {
  // Envia em UTC ("Z"): a plataforma guarda data e hora com fuso.
  time_t t = (time_t)momento;
  struct tm utc;
  gmtime_r(&t, &utc);
  char texto[25];
  strftime(texto, sizeof(texto), "%Y-%m-%dT%H:%M:%SZ", &utc);
  return String(texto);
}

// Resultado de um envio: o que fazer com a medição.
enum Resultado { ENVIADA, RECUSADA_DESCARTAR, BARRADA_PARAR, FALHA_TENTAR_DEPOIS };

Resultado enviar(const Medicao& m) {
  // A âncora precisa viver mais que o cliente: declarada antes dele.
  BearSSL::X509List ancora(CA_RAIZ);
  BearSSL::WiFiClientSecure cliente;
  if (TESTE_SEM_CERTIFICADO) {
    cliente.setInsecure();
  } else {
    cliente.setTrustAnchors(&ancora);
  }

  HTTPClient http;
  http.setTimeout(15000);
  String url = String(URL_DA_API) + "/v1/registros-de-coleta";
  if (!http.begin(cliente, url)) return FALHA_TENTAR_DEPOIS;

  http.addHeader("Content-Type", "application/x-www-form-urlencoded");
  http.addHeader("X-Chave-Aplicacao", CHAVE_DA_APLICACAO);
  http.addHeader("X-Credencial-Dispositivo", CREDENCIAL_DO_DISPOSITIVO);

  String corpo = String("serie_de_coleta_id=") + codificarParaFormulario(SERIE_DE_COLETA_ID) +
                 "&momento_do_fato=" + codificarParaFormulario(momentoEmTexto(m.momento).c_str()) +
                 "&origem=sensor" +
                 "&valor=" + String(m.valor, 1) +
                 "&unidade=" + codificarParaFormulario(UNIDADE);

  int codigo = http.POST(corpo);
  String resposta = codigo > 0 ? http.getString() : String();
  http.end();

  Serial.printf("  %s  %.1f %s -> HTTP %d\n", momentoEmTexto(m.momento).c_str(), m.valor,
                UNIDADE, codigo);
  if (codigo <= 0) {
    char erro[80];
    cliente.getLastSSLError(erro, sizeof(erro));
    Serial.printf("  Sem resposta (%s). TLS: %s\n", http.errorToString(codigo).c_str(), erro);
  }

  if (codigo == 201) {
    if (resposta.indexOf("\"a_conferir\":true") >= 0)
      Serial.println("  (valor fora da faixa esperada: entrou como \"a conferir\")");
    return ENVIADA;
  }
  // 400/404/422: a plataforma nunca vai aceitar esta medição (ex.: fora da
  // vigência do desafio). Mostra o motivo e descarta.
  if (codigo == 400 || codigo == 404 || codigo == 422) {
    Serial.println("  Recusada: " + resposta);
    return RECUSADA_DESCARTAR;
  }
  // 401/403: chave de aplicação ou credencial do dispositivo inválida,
  // revogada, ou a série foi encerrada. Avise o Mestre.
  if (codigo == 401 || codigo == 403) {
    Serial.println("  Barrada: confira a chave e a credencial com o Mestre. " + resposta);
    return BARRADA_PARAR;
  }
  // Sem resposta, 429 ou 5xx: tenta de novo no próximo ciclo.
  return FALHA_TENTAR_DEPOIS;
}

void enviarFila() {
  Serial.printf("Enviando %u medição(ões)...\n", (unsigned)estado.tamanhoDaFila);
  while (estado.tamanhoDaFila > 0) {
    Resultado r = enviar(estado.fila[0]);
    if (r == ENVIADA) {
      tirarDaFila();
      piscar(1, 80);
    } else if (r == RECUSADA_DESCARTAR) {
      tirarDaFila();
    } else if (r == BARRADA_PARAR) {
      piscar(5, 400);
      return;
    } else {
      piscar(3, 120);
      return;
    }
  }
}

// --- Um ciclo completo -----------------------------------------------------------
void ciclo() {
  estado.ciclos++;
  led(true);
  Serial.printf("\n=== Ciclo %lu ===\n", (unsigned long)estado.ciclos);

  bool online = conectarWiFi();
  if (online) acertarRelogio();

  float t = medirTemperatura();
  if (isnan(t)) {
    Serial.println("Sensor sem leitura. Confira os fios e o resistor de 4,7 kΩ.");
    piscar(2, 400);
  } else if (!relogioConfiavel()) {
    // Sem hora certa não há registro: a plataforma exige a hora da medição.
    Serial.printf("Medi %.1f %s, mas o relógio não está acertado. Descartada.\n", t, UNIDADE);
  } else {
    Serial.printf("Temperatura: %.1f %s%s\n", t, UNIDADE, online ? "" : " (hora estimada)");
    guardarNaFila(time(nullptr), t);
  }

  if (online && estado.tamanhoDaFila > 0) enviarFila();
  Serial.printf("Ficaram %u medição(ões) guardada(s).\n", (unsigned)estado.tamanhoDaFila);

  desligarWiFi();
  led(false);
}

void dormir() {
  uint64_t microssegundos = (uint64_t)INTERVALO_MINUTOS * 60ULL * 1000000ULL;
  // O limite do sono varia de placa para placa (~3 h); acima dele, corta.
  uint64_t maximo = ESP.deepSleepMax();
  if (microssegundos > maximo) microssegundos = maximo;

  time_t agora = time(nullptr);
  estado.relogioAoAcordar =
      agora > RELOGIO_MINIMO ? (uint32_t)(agora + microssegundos / 1000000ULL) : 0;
  salvarEstado();

  Serial.printf("Dormindo %lu minuto(s).\n", (unsigned long)(microssegundos / 60000000ULL));
  Serial.flush();
  ESP.deepSleep(microssegundos, WAKE_RF_DEFAULT);  // acorda de novo no setup()
}

// --- Arduino -----------------------------------------------------------------------
void setup() {
  Serial.begin(115200);
  delay(200);
  pinMode(PINO_DO_LED, OUTPUT);
  led(false);

  settimeofday_cb([](bool doNtp) {
    if (doNtp) ntpAcertou = true;
  });
  setenv("TZ", FUSO_HORARIO, 1);
  tzset();

  carregarEstado();
  restaurarRelogioEstimado();

#if defined(SENSOR_DS18B20)
  sonda.begin();
  sonda.setResolution(12);
#else
  dht.begin();
#endif

  ciclo();

  if (USAR_SONO_PROFUNDO) dormir();
}

void loop() {
  // Só chega aqui com USAR_SONO_PROFUNDO = false: o relógio segue correndo.
  static unsigned long ultimo = millis();
  if (millis() - ultimo >= (unsigned long)INTERVALO_MINUTOS * 60UL * 1000UL) {
    ultimo = millis();
    ciclo();
  }
  delay(1000);
}
