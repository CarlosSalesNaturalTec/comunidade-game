# Proposal

**PRD-01 — Backend API (núcleo)**, fatia sem número "Chave própria do sensor de temperatura"
do `openspec/cronograma-de-fatias.md`. Atende `RF-01-54` (revisto na v20 do PRD-01).
Decisão do fundador de 2026-12-01 — documento 09 §1, linha "Sensor de temperatura do
território"; documento 03 §1, princípio 2.

## Why

O sensor de temperatura construído na trilha Mapa Vivo grava medição no núcleo com a chave de
aplicação e a credencial de dispositivo. A chave fica gravada na placa e pode ser extraída
dela; hoje a única saída seria reusar a chave de uma das oito aplicações, e revogá-la
derrubaria aquela aplicação. O `RF-01-54` revisto dá ao sensor chave própria, e é a primeira
das três fatias do sensor: a fatia 42 do PRD-09 (o `config.h` preenchido pela App 09) depende
dela.

## What Changes

- A semeadura da implantação passa a emitir, em cada ambiente, também a chave do sensor de
  temperatura, de natureza "do projeto" e sem prazo de apresentação, ao lado das oito
  aplicações: 9 chaves por ambiente, 27 nos três (`RF-01-54`).
- Ambiente já semeado converge sem reemitir nada: rodar a semeadura de novo em homologação e
  produção emite só a chave do sensor, cujo segredo aparece uma única vez (`RN-01-35`).
- Nenhuma rota nova, nenhuma mudança de contrato: a rota `POST /v1/registros-de-coleta` já
  aceita qualquer chave vigente com a credencial de dispositivo (`RF-08-14`, `RF-01-67`).
- Documentação operacional da semeadura (`backend/README.md`) e o resumo do contexto em
  `openspec/config.yaml` passam a dizer 27 chaves.

## Capabilities

### New Capabilities

Nenhuma.

### Modified Capabilities

- `chave-de-aplicacao`: o requisito "A implantação semeia a chave de cada aplicação do
  projeto, por ambiente" passa a incluir a chave do sensor de temperatura — nove por ambiente,
  vinte e sete no total.

## Fora do escopo

- A tela da App 09 que emite a credencial e entrega o `config.h` (`RF-09-152`, `RF-09-153`,
  `RN-09-67`): fatia 42 do PRD-09.
- O firmware em `dispositivos/sensor-de-temperatura/` e a esteira dele: fatia do PRD-08.
- Como a App 09 obtém o segredo da chave do sensor para gravá-lo no `config.h`: design da
  fatia 42.

## Impact

- `backend/src/nucleo/chaves/semeadura.py` — a lista do que se semeia.
- `backend/tests/test_chave_de_aplicacao.py`, `backend/tests/test_cli.py` — contagem e nome
  das chaves semeadas.
- `backend/README.md` — seção "Semeadura".
- `openspec/config.yaml` — o número de chaves no contexto.
- Implantação: depois do merge, rodar `python -m nucleo.cli` em homologação e em produção e
  anotar o segredo da chave do sensor.
