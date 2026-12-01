# Tasks

## 1. Semeadura da chave do sensor

- [x] 1.1 Em `backend/src/nucleo/chaves/semeadura.py`, criar `DISPOSITIVOS_DO_PROJETO =
  ("sensor-de-temperatura",)` ao lado de `APLICACOES_DO_PROJETO` e fazer `semear_ambiente`
  percorrer as duas, com o comentário apontando documento 03 §§1, 1.2 (`RF-01-54`,
  `RN-01-51`). Verificação: tarefa 1.2.
- [x] 1.2 Em `backend/tests/test_chave_de_aplicacao.py`, ajustar os testes de semeadura para as
  nove chaves por ambiente e cobrir os cenários do delta: o sensor recebe a sua chave, de
  natureza "do projeto", em cada ambiente; ambiente já semeado com as oito recebe só a do
  sensor, com o segredo uma única vez; revogar a chave do sensor deixa as oito vigentes; e, em
  `backend/tests/test_credencial_de_dispositivo_rota.py`, a chave do sensor com credencial de
  dispositivo vigente grava registro de origem "sensor" (`RF-01-54`, `RN-01-51`, `RN-01-35`,
  `RF-01-53`, `RF-08-14`). Verificação: `uv run pytest tests/test_chave_de_aplicacao.py
  tests/test_credencial_de_dispositivo_rota.py -x` verde.
- [x] 1.3 Em `backend/tests/test_cli.py`, contar as chaves pela soma das duas tuplas e conferir
  que a saída lista `sensor-de-temperatura` (`RF-01-54`). Verificação:
  `uv run pytest tests/test_cli.py -x` verde.

## 2. Documentação

- [x] 2.1 Em `backend/README.md`, seção "Semeadura": 9 chaves por ambiente (as oito aplicações e
  o sensor), 27 nos três ambientes, e que rodar de novo num ambiente já semeado emite só a
  chave que falta — hoje, a do sensor, cujo segredo se anota na hora (`RF-01-54`,
  `RN-01-35`). Verificação: texto da seção.
- [x] 2.2 Em `openspec/config.yaml`, trocar "24 chaves semeadas na implantação" por 27, com o
  sensor de temperatura (`RF-01-54`). Verificação: `openspec validate --all` sem erro.
- [x] 2.3 Marcar em `openspec/cronograma-de-fatias.md` a linha "Chave própria do sensor de
  temperatura" do PRD-01 como implementada, com o slug da change. Em `docs/` nada muda: a
  decisão, o PRD-01 v20 e o documento 99 já entraram no PR #350. Verificação: linha do
  cronograma.

## Workflow follow-up

- Depois do merge: `python -m nucleo.cli` com `CG_AMBIENTE=homologacao` e, após a promoção,
  com `CG_AMBIENTE=producao`; anotar o segredo da chave `sensor-de-temperatura` de cada um.
