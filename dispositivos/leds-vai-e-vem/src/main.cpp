// =============================================================================
//  Comunidade Game — LEDs vai-e-vem (Arduino UNO e Mega)
// =============================================================================
//
//  Acende um LED de cada vez, indo e voltando: 1 → 2 → 3 → 2 → 1 → 2 → ...
//  Cada LED fica aceso por TEMPO_ACESO_MS; depois apaga e o próximo acende.
//
//  Ligação: cada LED com um resistor de 220 Ω até o GND (veja o README.md).
// =============================================================================

#include <Arduino.h>

// -----------------------------------------------------------------------------
//  DESAFIO DO ALUNO — só mexa neste bloco.
//
//  1. Quarto LED: ligue-o no pino 5 e acrescente o 5 à lista:  {2, 3, 4, 5}
//  2. Tempo aceso: troque 1000 (1 segundo) por outro valor em milissegundos.
// -----------------------------------------------------------------------------
const uint8_t PINOS_DOS_LEDS[] = {2, 3, 4};
const unsigned long TEMPO_ACESO_MS = 1000;
// -----------------------------------------------------------------------------

// Quantos LEDs há na lista — calculado sozinho, não precisa mudar.
const int QUANTIDADE_DE_LEDS = sizeof(PINOS_DOS_LEDS) / sizeof(PINOS_DOS_LEDS[0]);

int ledAtual = 0;  // posição do LED aceso na lista (começa no primeiro)
int sentido = 1;   // +1 = indo para o fim da lista; -1 = voltando para o começo

void setup() {
  for (int i = 0; i < QUANTIDADE_DE_LEDS; i++) {
    pinMode(PINOS_DOS_LEDS[i], OUTPUT);
    digitalWrite(PINOS_DOS_LEDS[i], LOW);
  }
  digitalWrite(PINOS_DOS_LEDS[ledAtual], HIGH);
}

void loop() {
  delay(TEMPO_ACESO_MS);

  // Com um LED só, não há para onde ir: ele fica aceso.
  if (QUANTIDADE_DE_LEDS < 2) {
    return;
  }

  // Chegou a uma das pontas? Inverte o sentido para voltar.
  if (ledAtual + sentido < 0 || ledAtual + sentido >= QUANTIDADE_DE_LEDS) {
    sentido = -sentido;
  }

  digitalWrite(PINOS_DOS_LEDS[ledAtual], LOW);  // apaga o atual
  ledAtual += sentido;
  digitalWrite(PINOS_DOS_LEDS[ledAtual], HIGH);  // acende o próximo
}
