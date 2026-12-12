# Proposta — Termômetro DHT22 para Arduino em `dispositivos/`

**PRD de origem:** nenhum — projeto didático transversal, sob a decisão do fundador de
2026-12-12 que admite em `dispositivos/` projetos para Arduino UNO e Mega (documento 03 §1.2,
documento 09 §1, "Projetos didáticos para Arduino em `dispositivos/`").
**Fatia:** sem número (`—`), linha "Termômetro DHT22 para Arduino" do bloco "Infraestrutura
transversal (sem PRD)" em `openspec/cronograma-de-fatias.md`.
**Identificadores:** **sem identificador novo**.

## Why

O segundo projeto didático leva o aluno do LED ao sensor: ler uma grandeza real e vê-la no
monitor serial, o passo que antecede a coleta de dados das trilhas.

## What Changes

- Nasce o projeto PlatformIO `dispositivos/termometro-dht22/`, para **Arduino UNO** e
  **Arduino Mega 2560**, com o mesmo código, no molde de `dispositivos/leds-vai-e-vem/`.
- O firmware lê o sensor **DHT22** ligado ao **pino digital 2** e escreve no monitor serial a
  **temperatura em °C**, a cada **2 segundos** — o intervalo mínimo de leitura do DHT22.
- Falha de leitura vira uma linha de aviso no monitor serial, em vez de número falso.
- **Desafio do aluno:** a umidade já é lida, mas **não é exibida**. Um interruptor no topo do
  `main.cpp` (`MOSTRAR_UMIDADE = false`) passa a `true` e a umidade relativa (%) aparece na
  mesma linha da temperatura.
- `README.md` com a ligação (5 V, GND, dados no pino 2 com resistor de 10 kΩ ao 5 V, quando o
  sensor não vem em módulo), o passo a passo no VS Code e o desafio.
- Job novo em `dispositivos-ci.yml` que compila os dois ambientes.
- Documento 03 §1.2: o projeto entra na árvore de `dispositivos/`.

## Capabilities

### New Capabilities

Nenhuma.

### Modified Capabilities

Nenhuma. Firmware didático sem contato com a plataforma; `skip_specs: true`, pelo precedente
de `2026-12-12-leds-vai-e-vem-arduino`.

## Fora do escopo

- Teste numa placa real — a change fecha com a compilação verde no CI.
- A solução do desafio — o código entregue sai com `MOSTRAR_UMIDADE = false`.
- Enviar a medição à plataforma — isso é o `dispositivos/sensor-de-temperatura/`.
- Outros sensores (DHT11, DS18B20) e outras placas.

## Impact

- **Código:** `dispositivos/termometro-dht22/`.
- **CI:** um job novo em `.github/workflows/dispositivos-ci.yml`.
- **Documentação:** árvore do documento 03 §1.2 e a linha do cronograma. Sem decisão nova:
  o documento 09 não muda.
- **Dependências:** `atmelavr@5.3.0` (já usada pelo projeto dos LEDs) e as bibliotecas
  `adafruit/DHT sensor library@1.4.6` e `adafruit/Adafruit Unified Sensor@1.1.14`, nas mesmas
  versões exatas do firmware do sensor.
