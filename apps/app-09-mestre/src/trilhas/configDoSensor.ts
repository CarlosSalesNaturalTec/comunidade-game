// O `config.h` do sensor de temperatura, montado no navegador a partir da
// credencial recém-emitida (`RF-09-153`). As macros são as do firmware
// (`docs/propostas/sensor-de-temperatura/firmware/include/config.exemplo.h`):
// mudar um nome lá exige mudar aqui. O núcleo não monta o arquivo porque não
// conhece o segredo da chave do sensor (design — decisões).

// Raízes da Google Trust Services que assinam o Firebase Hosting, por onde o
// núcleo é servido: GTS Root R1 (RSA) e GTS Root R4 (ECDSA), válidas até
// 2036. O firmware carrega o bloco inteiro como âncoras (design — decisões).
export const CERTIFICADO_RAIZ_DO_NUCLEO = `-----BEGIN CERTIFICATE-----
MIIFVzCCAz+gAwIBAgINAgPlk28xsBNJiGuiFzANBgkqhkiG9w0BAQwFADBHMQsw
CQYDVQQGEwJVUzEiMCAGA1UEChMZR29vZ2xlIFRydXN0IFNlcnZpY2VzIExMQzEU
MBIGA1UEAxMLR1RTIFJvb3QgUjEwHhcNMTYwNjIyMDAwMDAwWhcNMzYwNjIyMDAw
MDAwWjBHMQswCQYDVQQGEwJVUzEiMCAGA1UEChMZR29vZ2xlIFRydXN0IFNlcnZp
Y2VzIExMQzEUMBIGA1UEAxMLR1RTIFJvb3QgUjEwggIiMA0GCSqGSIb3DQEBAQUA
A4ICDwAwggIKAoICAQC2EQKLHuOhd5s73L+UPreVp0A8of2C+X0yBoJx9vaMf/vo
27xqLpeXo4xL+Sv2sfnOhB2x+cWX3u+58qPpvBKJXqeqUqv4IyfLpLGcY9vXmX7w
Cl7raKb0xlpHDU0QM+NOsROjyBhsS+z8CZDfnWQpJSMHobTSPS5g4M/SCYe7zUjw
TcLCeoiKu7rPWRnWr4+wB7CeMfGCwcDfLqZtbBkOtdh+JhpFAz2weaSUKK0Pfybl
qAj+lug8aJRT7oM6iCsVlgmy4HqMLnXWnOunVmSPlk9orj2XwoSPwLxAwAtcvfaH
szVsrBhQf4TgTM2S0yDpM7xSma8ytSmzJSq0SPly4cpk9+aCEI3oncKKiPo4Zor8
Y/kB+Xj9e1x3+naH+uzfsQ55lVe0vSbv1gHR6xYKu44LtcXFilWr06zqkUspzBmk
MiVOKvFlRNACzqrOSbTqn3yDsEB750Orp2yjj32JgfpMpf/VjsPOS+C12LOORc92
wO1AK/1TD7Cn1TsNsYqiA94xrcx36m97PtbfkSIS5r762DL8EGMUUXLeXdYWk70p
aDPvOmbsB4om3xPXV2V4J95eSRQAogB/mqghtqmxlbCluQ0WEdrHbEg8QOB+DVrN
VjzRlwW5y0vtOUucxD/SVRNuJLDWcfr0wbrM7Rv1/oFB2ACYPTrIrnqYNxgFlQID
AQABo0IwQDAOBgNVHQ8BAf8EBAMCAYYwDwYDVR0TAQH/BAUwAwEB/zAdBgNVHQ4E
FgQU5K8rJnEaK0gnhS9SZizv8IkTcT4wDQYJKoZIhvcNAQEMBQADggIBAJ+qQibb
C5u+/x6Wki4+omVKapi6Ist9wTrYggoGxval3sBOh2Z5ofmmWJyq+bXmYOfg6LEe
QkEzCzc9zolwFcq1JKjPa7XSQCGYzyI0zzvFIoTgxQ6KfF2I5DUkzps+GlQebtuy
h6f88/qBVRRiClmpIgUxPoLW7ttXNLwzldMXG+gnoot7TiYaelpkttGsN/H9oPM4
7HLwEXWdyzRSjeZ2axfG34arJ45JK3VmgRAhpuo+9K4l/3wV3s6MJT/KYnAK9y8J
ZgfIPxz88NtFMN9iiMG1D53Dn0reWVlHxYciNuaCp+0KueIHoI17eko8cdLiA6Ef
MgfdG+RCzgwARWGAtQsgWSl4vflVy2PFPEz0tv/bal8xa5meLMFrUKTX5hgUvYU/
Z6tGn6D/Qqc6f1zLXbBwHSs09dR2CQzreExZBfMzQsNhFRAbd03OIozUhfJFfbdT
6u9AWpQKXCBfTkBdYiJ23//OYb2MI3jSNwLgjt7RETeJ9r/tSQdirpLsQBqvFAnZ
0E6yove+7u7Y/9waLd64NnHi/Hm3lCXRSHNboTXns5lndcEZOitHTtNCjv0xyBZm
2tIMPNuzjsmhDYAPexZ3FL//2wmUspO8IFgV6dtxQ/PeEMMA3KgqlbbC1j+Qa3bb
bP6MvPJwNQzcmRk13NfIRmPVNnGuV/u3gm3c
-----END CERTIFICATE-----
-----BEGIN CERTIFICATE-----
MIICCTCCAY6gAwIBAgINAgPlwGjvYxqccpBQUjAKBggqhkjOPQQDAzBHMQswCQYD
VQQGEwJVUzEiMCAGA1UEChMZR29vZ2xlIFRydXN0IFNlcnZpY2VzIExMQzEUMBIG
A1UEAxMLR1RTIFJvb3QgUjQwHhcNMTYwNjIyMDAwMDAwWhcNMzYwNjIyMDAwMDAw
WjBHMQswCQYDVQQGEwJVUzEiMCAGA1UEChMZR29vZ2xlIFRydXN0IFNlcnZpY2Vz
IExMQzEUMBIGA1UEAxMLR1RTIFJvb3QgUjQwdjAQBgcqhkjOPQIBBgUrgQQAIgNi
AATzdHOnaItgrkO4NcWBMHtLSZ37wWHO5t5GvWvVYRg1rkDdc/eJkTBa6zzuhXyi
QHY7qca4R9gq55KRanPpsXI5nymfopjTX15YhmUPoYRlBtHci8nHc8iMai/lxKvR
HYqjQjBAMA4GA1UdDwEB/wQEAwIBhjAPBgNVHRMBAf8EBTADAQH/MB0GA1UdDgQW
BBSATNbrdP9JNqPV2Py1PsVq8JQdjDAKBggqhkjOPQQDAwNpADBmAjEA6ED/g94D
9J+uHXqnLrmvT/aDHQ4thQEd0dlq7A/Cr8deVl5c1RxYIigL9zC2L7F8AjEA8GE8
p/SgguMh1YQdc4acLa/KNJvxn7kjNuK8YAOdgLOaVsjh4rsUecrNIdSUtUlD
-----END CERTIFICATE-----`;

export interface DadosDoConfigDoSensor {
  urlDoNucleo: string;
  chaveDoSensor: string;
  identificador: string;
  segredo: string;
  serieDeColetaId: string;
  unidade: string;
}

// Texto que vai entre aspas numa macro C: barra invertida e aspas escapadas.
function textoC(valor: string): string {
  return valor.replace(/\\/g, "\\\\").replace(/"/g, '\\"');
}

export function montarConfigDoSensor(dados: DadosDoConfigDoSensor): string {
  const url = dados.urlDoNucleo.replace(/\/+$/, "");
  return `// =============================================================================
//  Comunidade Game — Sensor de temperatura do território
//  config.h — gerado pela Área do Mestre. Guarde este arquivo com cuidado: ele
//  traz o segredo do sensor, que não aparece de novo. Nunca o publique.
// =============================================================================
//
//  PARTE 1 — você (Guerreiro ou Guerreira) preenche: a rede Wi-Fi do local.
//  PARTE 2 — já veio preenchida pela plataforma. NÃO mexa.
//  PARTE 3 — ajustes da montagem. Só mude se o Mestre pedir.
//
// =============================================================================
#pragma once

// -----------------------------------------------------------------------------
//  PARTE 1 — A SUA REDE WI-FI
// -----------------------------------------------------------------------------
//  Escreva entre as aspas o nome da rede e a senha, exatamente como aparecem
//  no celular (maiúsculas e minúsculas contam). O NodeMCU só conecta em rede
//  de 2,4 GHz — rede "5G" não funciona.
#define WIFI_NOME   ""
#define WIFI_SENHA  ""

// -----------------------------------------------------------------------------
//  PARTE 2 — DADOS DA PLATAFORMA (não mexa)
// -----------------------------------------------------------------------------
#define URL_DA_API                "${textoC(url)}"
#define CHAVE_DA_APLICACAO        "${textoC(dados.chaveDoSensor)}"
#define CREDENCIAL_DO_DISPOSITIVO "${textoC(`${dados.identificador}.${dados.segredo}`)}"
#define SERIE_DE_COLETA_ID        "${textoC(dados.serieDeColetaId)}"
#define UNIDADE                   "${textoC(dados.unidade)}"

static const char CA_RAIZ[] = R"PEM(
${CERTIFICADO_RAIZ_DO_NUCLEO}
)PEM";

// -----------------------------------------------------------------------------
//  PARTE 3 — AJUSTES DA MONTAGEM
// -----------------------------------------------------------------------------
//  Qual sensor está ligado? Deixe UMA linha sem "//" na frente.
#define SENSOR_DS18B20     // sonda à prova d'água, fio de 1 m (recomendado)
// #define SENSOR_DHT22    // módulo branco, temperatura + umidade
// #define SENSOR_DHT11    // módulo azul, mais impreciso (±2 °C)

#define PINO_DO_SENSOR      D2
#define PINO_DO_LED         LED_BUILTIN
#define LED_ACENDE_EM_BAIXO true
#define INTERVALO_MINUTOS   30
#define USAR_SONO_PROFUNDO  true
#define FUSO_HORARIO        "<-03>3"
#define TESTE_SEM_CERTIFICADO false
`;
}
