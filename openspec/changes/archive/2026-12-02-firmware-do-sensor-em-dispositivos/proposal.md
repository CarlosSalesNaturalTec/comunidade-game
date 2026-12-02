# Proposta — Firmware do sensor em `dispositivos/`

**PRD de origem:** PRD-08 — Comunidades Virtuais e território.
**Fatia:** sem número (`—`), linha "Firmware do sensor em `dispositivos/`" do bloco do PRD-08
em `openspec/cronograma-de-fatias.md`.
**Identificadores:** pré-requisito técnico de `RF-08-14`, **sem identificador novo** — decisão
do fundador de 2026-12-01 (documento 09 §1, "Sensor de temperatura do território").

## Why

O núcleo já aceita o registro do sensor (`RF-08-14`), a chave própria existe (`RF-01-54`) e a
App 09 já entrega o `config.h` preenchido (`RF-09-153`), mas o firmware que usa tudo isso ainda
mora em `docs/propostas/` como rascunho, fora da pasta que o documento 03 §1.2 reserva e sem
nenhuma verificação automática. Esta é a última das três fatias do sensor, na ordem do
cronograma.

## What Changes

- O projeto PlatformIO sai de `docs/propostas/sensor-de-temperatura/firmware/` e vai para
  `dispositivos/sensor-de-temperatura/`, com o histórico preservado (`git mv`), sem mudança de
  comportamento do firmware.
- O passo a passo do PlatformIO e a tabela de ligação na placa vão para o `README.md` do
  projeto em `dispositivos/sensor-de-temperatura/`. Em `docs/propostas/sensor-de-temperatura/`
  ficam o guia de montagem em PDF e um README curto que aponta para `dispositivos/` (decisão
  do fundador, 2026-12-02).
- Nasce a esteira `dispositivos-ci.yml`, que **só compila** o projeto (`pio run`) a partir do
  `config.exemplo.h`, disparada pelo caminho da pasta e pelo próprio workflow — sem formatador
  nem analisador de C++, que não estão decididos (decisão do fundador, 2026-12-02).
- A esteira da documentação passa a acordar também com o Markdown de `dispositivos/`.
- As referências ao caminho antigo são corrigidas: o comentário de
  `apps/app-09-mestre/src/trilhas/configDoSensor.ts` e o README da proposta.
- A tabela "As três esteiras" do `CLAUDE.md`, o `CONTRIBUTING.md` e a lista de pastas do
  monorepo em `openspec/config.yaml` passam a citar `dispositivos/`.

## Capabilities

### New Capabilities

Nenhuma.

### Modified Capabilities

Nenhuma. A fatia move código e cria esteira: nenhum comportamento observável do núcleo ou das
aplicações muda, e o contrato que o firmware consome já está nas specs de `RF-08-14`,
`RF-01-54` e `RF-09-153`. Por isso a change declara `skip_specs: true`.

## Fora do escopo

- **Teste numa placa real.** A trava anotada na fatia segue aberta: a change fecha com a
  compilação verde no CI, e a linha do cronograma fica "implementado, testar na placa real"
  (decisão do fundador, 2026-12-02).
- Refazer o guia de montagem em PDF para o NodeMCU ESP8266 — ele segue como proposta em
  `docs/`.
- Formatador, _linter_ ou testes unitários do C++ — ferramenta não decidida.
- Firmware dos artefatos e do painel do Nexus — conteúdo da trilha 2 (PRD-10 §3.2).

## Impact

- **Código:** `dispositivos/sensor-de-temperatura/` (pasta nova de topo, já prevista no
  documento 03 §1.2); um comentário em `apps/app-09-mestre/`.
- **CI:** `.github/workflows/dispositivos-ci.yml` novo; `docs-ci.yml` ganha `dispositivos/**.md`.
- **Documentação:** `docs/propostas/sensor-de-temperatura/README.md` encurtado (segue na `nav`);
  `CLAUDE.md`, `CONTRIBUTING.md`, `openspec/config.yaml`; a linha da fatia no cronograma.
  Nenhum documento-fonte muda: a decisão já está nos documentos 03 §1.2 e 09 §1.
- **Dependências:** PlatformIO Core em versão exata, só no CI e na máquina de quem grava a
  placa. Nenhuma dependência nova no núcleo nem nas aplicações.
