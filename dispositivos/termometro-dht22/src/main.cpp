// =============================================================================
//  Comunidade Game — Termômetro DHT22 (Arduino UNO e Mega)
// =============================================================================
//
//  Lê o sensor DHT22 a cada 2 segundos e mostra a temperatura no monitor serial
//  (ícone de tomada na barra do PlatformIO, a 9600 baud):
//
//      Temperatura: 26.4 °C
//
//  Ligação: dados do DHT22 no pino 2, 5 V e GND (veja o README.md).
// =============================================================================

#include <Arduino.h>
#include <DHT.h>

// -----------------------------------------------------------------------------
//  DESAFIO DO ALUNO — só mexa neste bloco.
//
//  O DHT22 também mede a umidade do ar, e o programa já lê esse valor, mas não
//  o mostra. Troque false por true e a umidade aparece ao lado da temperatura:
//
//      Temperatura: 26.4 °C | Umidade: 61.0 %
// -----------------------------------------------------------------------------
const bool MOSTRAR_UMIDADE = false;
// -----------------------------------------------------------------------------

const uint8_t PINO_DO_SENSOR = 2;
// O DHT22 não aceita leituras com menos de 2 segundos entre uma e outra.
const unsigned long INTERVALO_DE_LEITURA_MS = 2000;

DHT sensor(PINO_DO_SENSOR, DHT22);

void setup() {
  Serial.begin(9600);
  sensor.begin();
  Serial.println("Termômetro DHT22 ligado. Primeira leitura em 2 segundos...");
}

void loop() {
  delay(INTERVALO_DE_LEITURA_MS);

  float temperatura = sensor.readTemperature();  // em graus Celsius
  float umidade = sensor.readHumidity();         // em porcentagem (%)

  // Sem resposta do sensor, a leitura vem como "não é número" (NaN).
  if (isnan(temperatura) || isnan(umidade)) {
    Serial.println("Falha ao ler o DHT22 — confira a ligação.");
    return;
  }

  Serial.print("Temperatura: ");
  Serial.print(temperatura, 1);
  Serial.print(" °C");

  if (MOSTRAR_UMIDADE) {
    Serial.print(" | Umidade: ");
    Serial.print(umidade, 1);
    Serial.print(" %");
  }

  Serial.println();
}
