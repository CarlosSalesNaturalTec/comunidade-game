# Proposal

**Origem:** PRD-09, fatia 43 do `openspec/cronograma-de-fatias.md`, com a fatia 37 do PRD-04 e a
19 do PRD-05. **Atende:** `RF-09-26`, `RF-09-117`, `RF-09-133`, `RF-09-150`, `RF-09-155`,
`RF-09-156`, `RN-09-65`, `RN-09-68` a `RN-09-71`, `RF-04-85`, `RN-04-43` e `RF-05-105`.
**Retira:** `RF-09-135` e `RN-09-55`. Decisão do fundador de 2026-12-14 (linha "O desafio
prático é uma atividade da missão" do documento 09; documento 11 §§2.2, 4, 5).

## Why

Na missão com prático, a atividade e o desafio prático descreviam o mesmo ato, e o lançamento
creditava duas vezes: o ponto do Resultado e os 5 do prático (caso real de 2026-12-14). O prático
passa a ser uma atividade da missão, e lançar o resultado dela é o julgamento.

## What Changes

- O Mestre autor **marca uma atividade da missão como prático** (`RF-09-155`): uma por missão,
  que então não tem quiz; a marca carrega forma de comprovação, critério de aceite, título curto
  e kit, e o enunciado passa a ser o da atividade. Atividade em equipe só recebe a marca no
  formato presencial (`RN-09-70`).
- **Lançar o resultado da atividade marcada é o julgamento** (`RF-09-117`, `RF-09-150`,
  `RN-09-65`); as demais atividades da missão se lançam sem julgamento.
- **BREAKING** — o cumpriu **grava o Resultado com o desfecho** e o ponto vem da tabela da
  atividade (`RF-09-133`, `RN-09-68`); **saem os 5 pontos do prático** (`RF-09-135`,
  `RN-09-55`). O julgamento da bancada passa a exigir o desfecho.
- Julgado na bancada, fora da tela da aula, o Resultado fica na **aula em andamento da
  comunidade ou na imediatamente anterior** (`RN-09-71`).
- **Prático em equipe** (`RF-09-156`, `RF-04-85`, `RN-04-43`, `RF-05-105`): entregue uma vez
  pelo aparelho da equipe, no caminho das equipes da App 01, vale pela equipe da aula; o cumpriu
  abre a missão seguinte, põe a comprovação no acervo e abre o kit de **cada integrante
  presente**.
- **BREAKING** — missão com o prático declarado à parte **migra à mão** (`RN-09-69`): até o
  Mestre marcar a atividade, a declaração e o julgamento daquele prático são recusados com o
  motivo; nada é migrado automaticamente e lançamento já gravado não muda.

## Capabilities

### New Capabilities

Nenhuma.

### Modified Capabilities

- `desbloqueio-da-missao`: a marca de prático na atividade, a declaração da equipe, o julgamento
  que grava Resultado, a aula de referência na bancada e a saída dos 5 pontos.
- `resultado-de-atividade`: o julgamento acompanha só o lançamento da atividade marcada.
- `pontos-niveis-e-badges`: sai a segunda via de crédito do prático.
- `area-do-mestre`: a marca na tela da missão, o desfecho na bancada e o julgamento no
  lançamento só na atividade marcada.
- `aplicacao-da-aula-presencial`: o prático em equipe entregue no caminho das equipes.

## Impact

- **Núcleo** (`backend/src/nucleo/`): `trilhas` (modelo da missão e do desbloqueio, declaração,
  submissão, julgamento e percurso), `resultados` (lançamento e julgamento), `pontuacao` (sai o
  crédito do prático), `atividades` (correção e remoção da atividade marcada); migração Alembic
  com colunas novas, sem migração de dado.
- **API**: `POST /v1/missoes/{id}/desbloqueio` aceita a atividade marcada; o julgamento da
  bancada recebe o desfecho; nasce a entrega do prático pela equipe da aula.
- **App 09**: tela do desafio de desbloqueio, bancada de "Desafios a julgar" e lançamento na
  aula. **App 01**: caminho das equipes e tela do desbloqueio. **App 05**: só leitura — percurso,
  acervo e kit já servidos pelo núcleo.
- Fora do escopo, como no PRD-09 §3.2 e no PRD-04 §3.2: nada novo; a atividade avulsa não tem
  prático.
