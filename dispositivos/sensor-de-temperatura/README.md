# Sensor de temperatura do território — firmware

Projeto **PlatformIO** para **NodeMCU ESP8266** (`nodemcuv2`), construído na trilha Mapa Vivo.
As decisões sobre o sensor estão no documento 09 (linha "Sensor de temperatura do território")
e nos documentos 02 §3 e 03 §§1, 1.1, 1.2. O guia de montagem em PDF segue como proposta em
`docs/propostas/sensor-de-temperatura/`.

O firmware compila no CI (`dispositivos-ci.yml`), mas **ainda não foi testado numa placa
real**.

O firmware usa o contrato já implementado: `POST /v1/registros-de-coleta` com origem `sensor`,
autenticado pelos cabeçalhos `X-Chave-Aplicacao` e `X-Credencial-Dispositivo`
(`identificador.segredo`).

## Como usar no VS Code com PlatformIO

1. Abra a pasta `dispositivos/sensor-de-temperatura/` no VS Code (_File → Open Folder_), com a
   extensão PlatformIO IDE.
2. Use o `config.h` que a App 09 entrega ao emitir a credencial do dispositivo, ou copie
   `include/config.exemplo.h` para `include/config.h` e preencha. O `config.h` fica fora do
   git porque guarda a senha do Wi-Fi e o segredo do dispositivo.
3. **Build** (✓) compila; **Upload** (→) grava pelo USB; **Monitor** (🔌) mostra o serial.

Pela linha de comando, com a versão do PlatformIO que o CI usa:

```bash
pip install -r requirements.txt
pio run
```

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

As macros do `config.exemplo.h` são reproduzidas pela App 09
(`apps/app-09-mestre/src/trilhas/configDoSensor.ts`): mudar um nome aqui exige mudar lá.
