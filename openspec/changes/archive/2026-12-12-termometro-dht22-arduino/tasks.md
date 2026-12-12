# Tasks

Sem identificador `RF`/`RN`: projeto didático sob a decisão do fundador de 2026-12-12 (ver
proposal).

## 1. Planejamento

- [x] 1.1 `openspec/cronograma-de-fatias.md`: linha "Termômetro DHT22 para Arduino" no bloco
      "Infraestrutura transversal (sem PRD)", situação `em andamento`.

## 2. Projeto PlatformIO

- [x] 2.1 `dispositivos/termometro-dht22/platformio.ini` com `[env:uno]` e
      `[env:megaatmega2560]` em `default_envs`, `atmelavr@5.3.0`, as duas bibliotecas da
      Adafruit em versão exata e `monitor_speed = 9600`; `requirements.txt` e `.gitignore` no
      molde dos LEDs. Verificável: `pio run` compila os dois ambientes no CI.
- [x] 2.2 `src/main.cpp`: bloco `DESAFIO DO ALUNO` com `MOSTRAR_UMIDADE = false`; leitura do
      DHT22 no pino 2 a cada 2 s; linha de temperatura em °C; umidade só com o interruptor
      ligado; aviso em falha de leitura. Verificável: simulação no computador com leitura
      válida, com falha e com o interruptor ligado.
- [x] 2.3 `README.md`: ligação, passo a passo no VS Code, exemplo da saída, o desafio e o
      aviso de que só foi compilado.

## 3. Esteira

- [x] 3.1 `.github/workflows/dispositivos-ci.yml`: job `termometro-dht22` que compila os dois
      ambientes. Verificável: job verde no PR.

## 4. Documentação

- [x] 4.1 Documento 03 §1.2: `termometro-dht22/` na árvore de `dispositivos/`. Sem decisão
      nova, o documento 09 não muda; nenhum arquivo novo em `docs/`. Ao arquivar, a linha do
      cronograma fica `implementado, testar na placa real`, com o slug.

> Na implementação, o registro do PlatformIO não estava ao alcance da sessão: a compilação
> para UNO e Mega fica com o CI. O programa foi conferido no computador, simulando o Arduino e
> o DHT22, com leitura válida, com falha e com o interruptor da umidade ligado.
