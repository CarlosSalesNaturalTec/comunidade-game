# Tasks

Todas as tarefas atendem ao pré-requisito técnico de `RF-08-14` (sem identificador novo).

## 1. Projeto em `dispositivos/`

- [x] 1.1 `git mv` de `docs/propostas/sensor-de-temperatura/firmware/` (`.gitignore`,
      `platformio.ini`, `include/config.exemplo.h`, `src/main.cpp`) para
      `dispositivos/sensor-de-temperatura/`, sem mudar o conteúdo; verificar com
      `git status` que os quatro aparecem como renomeados e que `include/config.h` segue
      ignorado (`git check-ignore`) — `RF-08-14`
- [x] 1.2 Criar `dispositivos/sensor-de-temperatura/requirements.txt` com
      `platformio==6.1.19` e conferir que `pip install -r` e
      `cp include/config.exemplo.h include/config.h && pio run` compilam localmente, se a rede
      do ambiente baixar a cadeia do ESP8266 — `RF-08-14`
- [x] 1.3 Criar `dispositivos/sensor-de-temperatura/README.md` com o que sai do README da
      proposta: contrato usado, passo a passo no VS Code com PlatformIO, tabela de ligação,
      diferenças do ESP8266 e a nota de que o teste em placa real segue pendente; verificar que
      os passos citam os caminhos novos — `RF-08-14`

## 2. Esteira de CI

- [x] 2.1 Criar `.github/workflows/dispositivos-ci.yml` (design, decisões 2 a 5): gatilho
      `dispositivos/**` sem `**.md` e o próprio workflow, Python, cache de `~/.platformio`,
      `pip install -r requirements.txt`, cópia do exemplo e `pio run`; verificar a sintaxe com
      `python -c "import yaml; yaml.safe_load(open(...))"` e, no PR, o job verde — `RF-08-14`
- [x] 2.2 Acrescentar `"dispositivos/**.md"` aos caminhos de `pull_request` e `push` do
      `docs-ci.yml`; verificar por `grep` nas duas listas — `RF-08-14`

## 3. Referências ao caminho antigo

- [x] 3.1 Corrigir o comentário de `apps/app-09-mestre/src/trilhas/configDoSensor.ts` para
      `dispositivos/sensor-de-temperatura/include/config.exemplo.h`; verificar com
      `grep -rn "propostas/sensor-de-temperatura/firmware"` fora de `openspec/changes/archive/`
      sem resultado em código — `RF-08-14`
- [x] 3.2 Encurtar `docs/propostas/sensor-de-temperatura/README.md`: sai o passo a passo e a
      tabela de ligação (agora em `dispositivos/`), fica a marcação `[Proposta]` do guia em
      PDF, o apontamento em texto simples para `dispositivos/sensor-de-temperatura/` e os
      próximos passos que restam (refazer o PDF, testar em placa); a entrada na `nav` do
      `mkdocs.yml` não muda — `RF-08-14`
- [x] 3.3 Citar `dispositivos/` como quarta esteira na tabela "As três esteiras" do
      `CLAUDE.md` (só compilar, `pio run`), no `CONTRIBUTING.md`, junto às esteiras do backend
      e dos frontends, e na lista de pastas do monorepo de `openspec/config.yaml` — `RF-08-14`

## 4. Documentação

- [x] 4.1 Em `openspec/cronograma-de-fatias.md`, a linha "Firmware do sensor em
      `dispositivos/`" do PRD-08 passa a trazer o slug da change e a situação
      "implementado, testar na placa real". Nenhum documento-fonte, documento 09, PRD,
      `docs/prds/index.md` nem documento 99 muda: a decisão já está nos documentos 03 §1.2 e
      09 §1, e o doc 99 §8 já diz que o firmware fica em `dispositivos/` — `RF-08-14`
