# LEDs vai-e-vem — Arduino UNO e Mega

Projeto **PlatformIO** didático para **Arduino UNO** (`uno`) e **Arduino Mega 2560**
(`megaatmega2560`), com o mesmo código para as duas placas. Três LEDs acendem um de cada
vez, indo e voltando — **1 → 2 → 3 → 2 → 1 → …** —, e cada um fica aceso **1 segundo**.

O projeto compila no CI (`dispositivos-ci.yml`), mas **ainda não foi testado numa placa
real**.

## Ligação na placa

| LED      | Pino digital | Ligação                                                       |
| -------- | ------------ | ------------------------------------------------------------- |
| 1        | **2**        | perna longa (+) no pino; perna curta (−) ao resistor de 220 Ω |
| 2        | **3**        | idem                                                          |
| 3        | **4**        | idem                                                          |
| Resistor | —            | a outra ponta de cada resistor no **GND** da placa            |

Os pinos são os mesmos no UNO e no Mega.

## Como usar no VS Code com PlatformIO

1. Abra a pasta `dispositivos/leds-vai-e-vem/` no VS Code (_File → Open Folder_), com a
   extensão PlatformIO IDE.
2. Na barra inferior, escolha o ambiente da sua placa: `env:uno` ou `env:megaatmega2560`.
3. **Build** (✓) compila; **Upload** (→) grava pelo USB.

Pela linha de comando, com a versão do PlatformIO que o CI usa:

```bash
pip install -r requirements.txt
pio run -e uno -t upload
```

## Desafios do aluno

Os dois desafios se resolvem no bloco **DESAFIO DO ALUNO**, no topo de `src/main.cpp`.
Nenhuma outra linha precisa mudar.

1. **Quarto LED.** Monte mais um LED com resistor no **pino 5** e acrescente o `5` à lista:
   `{2, 3, 4, 5}`. A sequência passa a ser 1 → 2 → 3 → 4 → 3 → 2 → 1.
2. **Tempo aceso.** Troque o `1000` de `TEMPO_ACESO_MS` — o tempo é em milissegundos:
   `500` é meio segundo; `2000`, dois segundos.
