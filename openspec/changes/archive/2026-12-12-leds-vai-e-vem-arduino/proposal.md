# Proposta — LEDs vai-e-vem para Arduino em `dispositivos/`

**PRD de origem:** nenhum — infraestrutura didática transversal, decisão do fundador de
2026-12-12, pelo precedente de `2026-11-17-ambiente-de-homologacao`.
**Fatia:** sem número (`—`), linha "LEDs vai-e-vem para Arduino" do bloco "Infraestrutura
transversal (sem PRD)" em `openspec/cronograma-de-fatias.md`.
**Identificadores:** **sem identificador novo**. A decisão entra no documento 03 §1.2 e no
documento 09 §1 nesta change, antes do código.

## Why

`dispositivos/` só tem o firmware do sensor, para NodeMCU ESP8266, e nenhum projeto de
primeiro contato com a placa — o "pisca-LED" que abre qualquer oficina de eletrônica. O
fundador decidiu que a pasta passa a guardar também projetos didáticos para **Arduino UNO e
Mega**, começando por três LEDs em vai-e-vem que o aluno altera como exercício.

## What Changes

- Nasce o projeto PlatformIO `dispositivos/leds-vai-e-vem/`, aberto no VS Code com a extensão
  PlatformIO IDE, com dois ambientes — **Arduino UNO** e **Arduino Mega 2560** — sobre o mesmo
  código.
- O firmware acende **três LEDs, um de cada vez, nos pinos digitais 2, 3 e 4**, na sequência
  de ida e volta **1 → 2 → 3 → 2 → 1 → …**: cada LED fica aceso **1 segundo**, apaga, e o
  próximo acende em seguida.
- O código é escrito para o exercício do aluno: a lista de pinos e o tempo aceso ficam no topo
  do `main.cpp`, marcados, de modo que **acrescentar um quarto LED (pino 5)** é uma edição na
  lista e **mudar o tempo** é uma edição num número — nenhuma outra linha muda.
- O `README.md` do projeto traz a ligação na placa (LED com resistor de 220 Ω ao GND), o passo
  a passo no VS Code e os dois desafios do aluno.
- A esteira `dispositivos-ci.yml` ganha um job que **compila os dois ambientes** do projeto,
  com plataforma e PlatformIO em versão exata.
- O documento 03 §1.2 passa a admitir na pasta os projetos didáticos para Arduino UNO e Mega,
  e o documento 09 §1 registra a decisão em "Já decididos".

## Capabilities

### New Capabilities

Nenhuma.

### Modified Capabilities

Nenhuma. O projeto é firmware didático sem contato com o núcleo nem com as aplicações: não há
comportamento da plataforma a especificar. Por isso a change declara `skip_specs: true`, pelo
precedente de `2026-12-02-firmware-do-sensor-em-dispositivos`.

## Fora do escopo

- **Teste numa placa real** — a change fecha com a compilação verde no CI, como o firmware do
  sensor.
- A solução dos desafios do aluno — quarto LED e tempo novo não entram no código entregue.
- Vincular o projeto a trilha, missão ou atividade da plataforma — não há PRD que o preveja.
- Formatador, _linter_ ou teste unitário de C++ — ferramenta não decidida.
- Outras placas além de UNO e Mega.

## Impact

- **Código:** `dispositivos/leds-vai-e-vem/` (pasta nova sob `dispositivos/`, que já existe).
- **CI:** um job novo em `.github/workflows/dispositivos-ci.yml`; o gatilho por caminho já
  cobre a pasta.
- **Documentação:** documento 03 §1.2 (texto e árvore de pastas), documento 09 §1, linha nova
  no cronograma. Nenhum arquivo novo em `docs/`, e por isso a `nav` não muda.
- **Dependências:** plataforma `atmelavr` em versão exata e o PlatformIO Core já fixado no
  `requirements.txt` do sensor. Nada muda no núcleo nem nas aplicações.
