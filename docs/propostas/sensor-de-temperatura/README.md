# Sensor de temperatura do território — proposta

`[Proposta]` — o guia de montagem ainda é do ESP32. As decisões sobre o sensor estão no
documento 09 (linha "Sensor de temperatura do território") e nos documentos 02 §3 e 03 §§1,
1.1, 1.2. O firmware, com o passo a passo do PlatformIO e a ligação na placa, está em
`dispositivos/sensor-de-temperatura/`, na raiz do repositório.

## Conteúdo

| Arquivo                                      | O que é                                                |
| -------------------------------------------- | ------------------------------------------------------ |
| `guia-de-montagem-sensor-de-temperatura.pdf` | Guia ilustrado: materiais, ligação, abrigo, instalação |

## Próximos passos

1. Refazer o guia de montagem para o NodeMCU ESP8266: o PDF atual é do ESP32 e manda ligar os
   dados em "D4 (GPIO 4)" — no NodeMCU, D4 é o GPIO 2, pino do LED e da partida da placa.
2. Testar o firmware numa placa real.
