# Design — Firmware do sensor em `dispositivos/`

## Context

O projeto PlatformIO já existe e fixa plataforma e bibliotecas em versão exata
(`platformio.ini`: `espressif8266@4.2.1`, `nodemcuv2`). Ele lê `include/config.h`, que fica
fora do git; o modelo versionado é `include/config.exemplo.h`, cujas macros a App 09 reproduz
em `configDoSensor.ts` (`RF-09-153`). As esteiras existentes (`backend-ci.yml`,
`frontend-ci.yml`) disparam só pelo caminho que cobrem, o próprio workflow incluído.

## Goals / Non-Goals

**Goals:** a pasta `dispositivos/sensor-de-temperatura/` compila do zero numa máquina limpa,
pelo CI e pelo VS Code com PlatformIO, sem passo manual além de copiar o `config.h`.

**Non-Goals:** alterar o firmware; testar na placa; ferramenta de qualidade para C++.

## Decisions

1. **Projeto na raiz de `dispositivos/sensor-de-temperatura/`, sem subpasta `firmware/`.** O
   documento 03 §1.2 diz "um projeto PlatformIO por dispositivo"; a pasta do dispositivo é o
   projeto. `git mv` de cada arquivo, para o histórico seguir.
   - Descartado: manter `firmware/` dentro — nível a mais sem nada ao lado.
2. **O CI compila com `cp include/config.exemplo.h include/config.h && pio run`.** O exemplo é
   C válido com valores fictícios; compilá-lo prova também que o modelo que a App 09 segue não
   quebrou o firmware.
   - Descartado: um `config.h` próprio do CI — divergiria do modelo sem ninguém ver.
3. **PlatformIO Core em versão exata**, num `requirements.txt` da pasta (`platformio==6.1.19`),
   instalado por `pip install -r`. A regra do `CLAUDE.md` de fixar a CLI vale aqui pelo mesmo
   motivo: ela é baixada a cada execução.
   - Descartado: `pip install platformio` sem versão.
4. **Cache de `~/.platformio`** pela `actions/cache`, com a chave do hash de `platformio.ini` e
   `requirements.txt`: a cadeia de compilação do ESP8266 tem centenas de MB.
5. **Gatilho:** `dispositivos/**` exceto `**.md`, e `.github/workflows/dispositivos-ci.yml`,
   em `pull_request` e `push` para `main`, mais `workflow_dispatch` — o molde do
   `backend-ci.yml`. Um job por dispositivo; hoje só este.
6. **O Markdown de `dispositivos/` entra no `docs-ci.yml`** por `"dispositivos/**.md"`, ao lado
   de `backend/**.md` e dos demais, pelo motivo já escrito no comentário daquele workflow.

## Risks / Trade-offs

- [Compilar não prova que mede nem que grava na API] → a linha do cronograma fica
  "implementado, testar na placa real", e o teste é do fundador.
- [O `config.h` real de um Guerreiro(a) cair no git] → o `.gitignore` do projeto, que já o
  ignora, vai junto no `git mv`.
- [Mudança nas macros quebrar a App 09 em silêncio] → o comentário de `configDoSensor.ts`
  passa a apontar o caminho novo; o CI do firmware compila o exemplo a cada mudança.
