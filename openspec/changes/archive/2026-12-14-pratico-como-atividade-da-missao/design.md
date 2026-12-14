# Design

## Context

O prático vive hoje em colunas da `Missao` (`tipo_do_desafio_de_desbloqueio`,
`desafio_de_desbloqueio_enunciado`, `desafio_pratico_*`), e o fato de cada Guerreiro(a) em
`DesbloqueioDaMissao`, uma linha por par Guerreiro(a)–missão. O julgamento corre em
`trilhas.regra.julgar_desafio_pratico` (bancada) e em `julgar_pratico_no_lancamento`, chamado por
`resultados.regra.registrar_resultado`; o crédito de 5 sai de
`pontuacao.regra` (`VALOR_DO_DESBLOQUEIO_PRATICO`). O `Resultado` exige `aula_id`. A produção da
missão em equipe já é entrega única da equipe da aula (`producao-da-missao`), e a aula de
referência da comunidade já existe em `aulas.regra.aula_de_referencia_da_comunidade`.

## Goals / Non-Goals

**Goals:** a marca na atividade, o julgamento que grava `Resultado`, a declaração da equipe da
aula e a saída do crédito de 5 — sem mexer no quiz, na sondagem nem na retomada.

**Non-Goals:** migrar automaticamente os práticos antigos (`RN-09-69`); reescrever crédito ou
histórico já gravado; prático em equipe on-line.

## Decisions

1. **A marca é um ponteiro da missão para a atividade**: `missao.atividade_do_pratico_id`
   (FK nula para `atividade`). Forma, critério, título curto e kit seguem nas colunas
   `desafio_pratico_*` da missão; o enunciado passa a ser lido da atividade, e
   `desafio_de_desbloqueio_enunciado` fica só para o legado. "Uma por missão" sai do próprio
   desenho. Prático legado = `tipo` prático com o ponteiro nulo: declaração e julgamento
   recusados com 422.
   - Descartado: coluna booleana na `atividade` — exigiria trava de unicidade por missão e
     moveria quatro colunas sem ganho.
2. **O julgamento cumprido chama o lançamento**: `julgar_desafio_pratico` passa a exigir o
   `desfecho` no cumpriu e grava o `Resultado` pela mesma rotina de `resultados`, com a
   comprovação como comprovante (mesma referência de mídia, sem cópia). O ponto sai da regra do
   `Resultado`; `creditar_pontuacao_do_desbloqueio_pratico` e a constante de 5 saem. A origem
   `desafio_pratico` do histórico permanece, para os lançamentos antigos.
3. **Aula do Resultado na bancada**: a da declaração da equipe, quando houver; senão
   `aula_de_referencia_da_comunidade` (em andamento ou imediatamente anterior); sem aula, 422.
4. **Declaração da equipe = uma linha por integrante presente**: `desbloqueio_da_missao` ganha
   `equipe_id` e `aula_id`, nulos no individual. A rota nova
   `POST /v1/equipes/{id_da_equipe}/missoes/{id_da_missao}/desbloqueio`, no molde de
   `POST /v1/equipes/{id}/producao`, grava a linha de cada integrante com presença vigente, com a
   mesma comprovação; o envio da mídia reusa a sessão retomável existente, com a referência da
   equipe. A bancada agrupa por `equipe_id` e julga o grupo num ato; o `Resultado` sai por
   integrante (`_expandir_equipe`).
   - Na execução: a programação da equipe traz `pratico_da_equipe` (forma, critério, título)
     na atividade marcada em equipe, e o percurso traz `em_equipe`, para a App 01 entregar pela
     equipe e o percurso individual só encaminhar. A mídia, única, fica no `Resultado` do
     primeiro integrante — `comprovante_referencia` é única —; os demais levam a forma sem
     referência, e a declaração de cada um segue com a mídia para acervo e kit.
   - Descartado: linha única da equipe com Guerreiro(a) nulo — quebraria o percurso, o acervo e
     o kit, que são lidos por par Guerreiro(a)–missão.
5. **Migração Alembic só de esquema**: três colunas nulas, sem tocar dado.

## Risks / Trade-offs

- **Práticos pendentes ficam travados até a marca** → a App 09 sinaliza a missão legada na
  tela do desafio e na bancada.
- **O julgamento da bancada muda de contrato** (desfecho obrigatório no cumpriu) → App 09 e
  núcleo sobem juntos nesta change.
- **Comunidade sem aula recusa o julgamento** → caso raro; o motivo diz o que falta.
