# Design — LEDs vai-e-vem para Arduino

## Context

O molde é `dispositivos/sensor-de-temperatura/` (change
`2026-12-02-firmware-do-sensor-em-dispositivos`): um projeto PlatformIO por pasta, versões
exatas no `platformio.ini` e no `requirements.txt`, README com o passo a passo no VS Code e um
job de compilação em `dispositivos-ci.yml`. Aqui não há `config.h`, rede nem segredo.

## Goals / Non-Goals

**Goals:** o mesmo `main.cpp` compila para UNO e Mega; o aluno cumpre os dois desafios
editando só o bloco marcado no topo do arquivo.

**Non-Goals:** biblioteca externa, temporização sem bloqueio, teste unitário do firmware.

## Decisions

- **Dois ambientes, um código.** `[env:uno]` (`board = uno`) e `[env:megaatmega2560]`, ambos
  em `default_envs`, para que `pio run` e o CI compilem os dois. Plataforma
  `atmelavr` em versão exata, conferida no registro do PlatformIO ao implementar.
  Descartado: duas pastas, uma por placa — duplicaria o exercício.
- **Bloco do aluno no topo.** `const uint8_t PINOS_DOS_LEDS[] = {2, 3, 4};` e
  `const unsigned long TEMPO_ACESO_MS = 1000;`, sob um comentário `DESAFIO DO ALUNO`. A
  quantidade de LEDs sai de `sizeof`, nunca de um número escrito à parte — acrescentar o
  pino 5 à lista basta. Os pinos 2 a 5 existem nas duas placas.
- **Ida e volta pelo índice.** Guarda-se o índice atual e o sentido (`+1`/`-1`); o sentido
  inverte ao chegar à primeira ou à última posição, o que dá 1 → 2 → 3 → 2 → 1 sem repetir as
  pontas e vale para qualquer quantidade. Com um LED só, ele fica aceso.
- **A cada passo:** apaga o LED atual, acende o próximo e espera `TEMPO_ACESO_MS` com
  `delay()`. Descartado: `millis()` sem bloqueio — mais difícil de ler para quem está no
  primeiro projeto, e o programa não faz mais nada.
- **Identificadores e comentários em português**, como no resto do repositório.
- **CI:** job `leds-vai-e-vem` irmão do `sensor-de-temperatura`, com cache próprio chaveado
  pelo `platformio.ini` e pelo `requirements.txt` da pasta. O `requirements.txt` repete o
  `platformio==` do sensor: cada projeto é aberto sozinho no VS Code.

## Risks / Trade-offs

- [Sem placa real, o CI só prova que compila] → o README diz isso, como no sensor.
- [Duas cópias da versão do PlatformIO] → subir a versão é ato revisado; o PR que subir uma
  sobe as duas.
