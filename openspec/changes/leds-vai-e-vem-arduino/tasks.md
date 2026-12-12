# Tasks

Sem identificador `RF`/`RN`: decisão do fundador de 2026-12-12, sem PRD (ver proposal).

## 1. Decisão nos documentos-fonte

- [x] 1.1 Documento 03 §1.2: admitir em `dispositivos/` os projetos didáticos para Arduino UNO
      e Mega e acrescentar `leds-vai-e-vem/` à árvore de pastas; documento 09 §1: linha nova
      em "Já decididos", com a data de 2026-12-12. Verificável: `git diff --stat` mostra os
      dois arquivos.
- [x] 1.2 `openspec/cronograma-de-fatias.md`: linha "LEDs vai-e-vem para Arduino" no bloco
      "Infraestrutura transversal (sem PRD)", situação `em andamento`.

## 2. Projeto PlatformIO

- [x] 2.1 `dispositivos/leds-vai-e-vem/platformio.ini` com `[env:uno]` e
      `[env:megaatmega2560]` em `default_envs`, plataforma `atmelavr` em versão exata, e
      `requirements.txt` com o mesmo `platformio==` do sensor. Verificável: `pio run` compila
      os dois ambientes.
- [x] 2.2 `src/main.cpp`: bloco `DESAFIO DO ALUNO` no topo com `PINOS_DOS_LEDS = {2, 3, 4}`
      e `TEMPO_ACESO_MS = 1000`; quantidade por `sizeof`; sequência de ida e volta
      1 → 2 → 3 → 2 → 1, um LED aceso por vez. Verificável: leitura do código e compilação;
      acrescentar `5` à lista e trocar o tempo compila sem mexer em outra linha (conferido
      localmente e desfeito).
- [x] 2.3 `README.md`: tabela de ligação (pinos 2, 3, 4, resistor de 220 Ω, GND), passo a
      passo no VS Code com PlatformIO, como escolher o ambiente UNO ou Mega, os dois desafios
      do aluno (quarto LED no pino 5; tempo aceso) e o aviso de que só foi compilado.

## 3. Esteira

- [x] 3.1 `.github/workflows/dispositivos-ci.yml`: job `leds-vai-e-vem` que instala o
      `requirements.txt` da pasta e roda `pio run`, com cache chaveado pelos arquivos dela.
      Verificável: o job aparece verde no PR.

## 4. Documentação

- [x] 4.1 Conferir se o documento 99 cita a lista de projetos de `dispositivos/` e
      atualizá-lo só se citar; nenhum arquivo novo em `docs/`, e a `nav` não muda. Linha do
      cronograma fica `implementado, testar na placa real` ao arquivar, com o slug.

> Na implementação, o registro do PlatformIO não estava ao alcance da sessão: a compilação
> para UNO e Mega fica com o CI. A sequência de ida e volta foi conferida no computador com
> 1, 3 e 4 LEDs, simulando as chamadas do Arduino.
