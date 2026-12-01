# Sensor de temperatura do território — proposta

`[Proposta]` — o firmware ainda não foi compilado nem testado em placa. As decisões sobre o
sensor estão no documento 09 (linha "Sensor de temperatura do território") e nos documentos
02 §3 e 03 §§1, 1.1, 1.2; o código vai para `dispositivos/sensor-de-temperatura/` pela fatia do
PRD-08 em `openspec/cronograma-de-fatias.md`.

## Conteúdo

| Arquivo                                      | O que é                                                   |
| -------------------------------------------- | --------------------------------------------------------- |
| `firmware/`                                  | Projeto PlatformIO para **NodeMCU ESP8266** (`nodemcuv2`) |
| `guia-de-montagem-sensor-de-temperatura.pdf` | Guia ilustrado: materiais, ligação, abrigo, instalação    |

O firmware usa o contrato já implementado: `POST /v1/registros-de-coleta` com origem `sensor`,
autenticado pelos cabeçalhos `X-Chave-Aplicacao` e `X-Credencial-Dispositivo`
(`identificador.segredo`).

## Como usar no VS Code com PlatformIO

1. Abra a pasta `firmware/` no VS Code (_File → Open Folder_), com a extensão PlatformIO IDE.
2. Copie `include/config.exemplo.h` para `include/config.h` e preencha. O `config.h` fica
   fora do git porque guarda a senha do Wi-Fi e o segredo do dispositivo.
3. **Build** (✓) compila; **Upload** (→) grava pelo USB; **Monitor** (🔌) mostra o serial.

| Ligação no NodeMCU | Pino                                                      |
| ------------------ | --------------------------------------------------------- |
| Dados do sensor    | **D2** (GPIO 4), com resistor de 4,7 kΩ ao 3V3 no DS18B20 |
| Energia e terra    | **3V3** e **GND** — nunca 5 V nem VIN                     |
| Sono profundo      | fio entre **D0** e **RST**; tire-o para gravar pelo USB   |
| LED de aviso       | o azul da placa (D4), que acende em nível baixo           |

Diferenças do ESP8266 que o firmware já trata: o relógio e a RAM se perdem no sono profundo
(a fila e a hora prevista vão para a memória RTC, com CRC); o sono dura no máximo ~3 h; sem
acertar o relógio pela internet por mais de 12 h, a medição é descartada em vez de ir com hora
errada.

## Próximos passos

1. Fatias do cronograma, nesta ordem: chave própria do sensor (PRD-01), credencial e arquivo de
   configuração na App 09 (fatia 42 do PRD-09) e firmware em `dispositivos/` (PRD-08).
2. Refazer o guia de montagem para o NodeMCU ESP8266: o PDF atual é do ESP32 e manda ligar os
   dados em "D4 (GPIO 4)" — no NodeMCU, D4 é o GPIO 2, pino do LED e da partida da placa.
3. Compilar e testar numa placa real.
