# Termômetro DHT22 — Arduino UNO e Mega

Projeto **PlatformIO** didático para **Arduino UNO** (`uno`) e **Arduino Mega 2560**
(`megaatmega2560`), com o mesmo código para as duas placas. Lê o sensor **DHT22** a cada
**2 segundos** e mostra a temperatura no monitor serial.

O projeto compila no CI (`dispositivos-ci.yml`), mas **ainda não foi testado numa placa
real**.

## Ligação na placa

| Pino do DHT22 | Na placa                                                        |
| ------------- | --------------------------------------------------------------- |
| VCC (+)       | **5V**                                                          |
| Dados (out)   | **pino digital 2**                                              |
| GND (−)       | **GND**                                                         |
| Resistor      | 10 kΩ entre Dados e 5V — só no sensor solto; o módulo já o traz |

Os pinos são os mesmos no UNO e no Mega. O sensor solto tem quatro pernas: da esquerda para a
direita, com a grade virada para você, VCC, Dados, sem uso e GND.

## Como usar no VS Code com PlatformIO

1. Abra a pasta `dispositivos/termometro-dht22/` no VS Code (_File → Open Folder_), com a
   extensão PlatformIO IDE.
2. Na barra inferior, escolha o ambiente da sua placa: `env:uno` ou `env:megaatmega2560`.
3. **Build** (✓) compila; **Upload** (→) grava pelo USB; **Monitor** (🔌) abre o monitor
   serial, já em 9600 baud.

Pela linha de comando, com a versão do PlatformIO que o CI usa:

```bash
pip install -r requirements.txt
pio run -e uno -t upload -t monitor
```

No monitor aparece uma linha a cada 2 segundos:

```text
Temperatura: 26.4 °C
```

Se aparecer `Falha ao ler o DHT22 — confira a ligação.`, revise os fios e o resistor. Se o
`°` sair trocado, o monitor não está em UTF-8.

## Desafio do aluno

**Mostrar a umidade.** O programa já lê a umidade do ar, mas não a exibe. No bloco
**DESAFIO DO ALUNO**, no topo de `src/main.cpp`, troque `MOSTRAR_UMIDADE = false` por `true`,
grave de novo e veja:

```text
Temperatura: 26.4 °C | Umidade: 61.0 %
```
