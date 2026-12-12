# Design — Termômetro DHT22 para Arduino

## Context

Mesmo molde de `dispositivos/leds-vai-e-vem/` (dois ambientes, `atmelavr@5.3.0`, compilação
no CI) e mesmas bibliotecas do DHT de `dispositivos/sensor-de-temperatura/`, nas versões já
fixadas lá.

## Decisions

- **Leitura a cada 2 s** com `delay()`: é o mínimo do DHT22, e ler mais rápido devolve o valor
  anterior ou falha. Descartado: `millis()` — o programa não faz mais nada.
- **Pino 2**, que existe nas duas placas e não é pino de comunicação serial.
- **Interruptor `const bool MOSTRAR_UMIDADE = false;`** no bloco `DESAFIO DO ALUNO`, em vez de
  linhas comentadas: o CI compila também o caminho da umidade, e o desafio não depende de
  acertar a sintaxe ao descomentar. A umidade é lida sempre; só a exibição muda.
- **Saída em uma linha por leitura**, `Temperatura: 26.4 °C` e, com o desafio,
  `Temperatura: 26.4 °C | Umidade: 61.0 %`, a 9600 baud — o padrão do monitor serial do
  PlatformIO e da IDE do Arduino.
- **Falha de leitura** (`isnan`): imprime `Falha ao ler o DHT22 — confira a ligação.` e
  espera a próxima leitura.

## Risks / Trade-offs

- [Sem placa real, o CI só prova que compila] → o README diz isso.
- [`°` em UTF-8 pode aparecer trocado num monitor configurado em outra codificação] → o
  monitor do PlatformIO usa UTF-8; o README avisa.
