# Tasks

## 1. Núcleo — o lançamento guarda a data do fato

- [x] 1.1 `historico_de_pontuacao/modelo.py`: coluna `momento_do_fato` (timestamptz, `NOT NULL`,
      `server_default now()`) e o índice `(guerreiro_id, momento_do_fato, id)` no lugar do de
      `registrado_em` (`RF-01-88`, design — decisões 1 e 4)
- [x] 1.2 Migração Alembic sobre `e2f4a6b8c0d1`: coluna anulável, preenchimento com
      `registrado_em` e, por `referencia_id`, com a data do Resultado (resultado e mérito), da
      presença, da ocorrência de conduta e do registro de coleta, com o gatilho de somente
      inserção desligado só em volta dos `UPDATE`; depois `NOT NULL`, troca de índice e
      `downgrade` (`RF-01-88`, `RN-01-67`, design — decisão 5)
- [x] 1.3 `historico_de_pontuacao/lancamento.py`, `pontuacao/regra.py` e `ponto_extra/regra.py`:
      `momento_do_fato: datetime | None = None` em `lancar_movimento_regular`/`_extra`,
      `creditar_ponto_regular`, `debitar_ponto_regular`, `creditar_ponto_extra`,
      `debitar_ponto_extra` e `estornar_ponto_extra_da_presenca` (`RF-01-88`, design — decisão 2)
- [x] 1.4 Chamadores com data do fato passam a data: `creditar_pontuacao_do_resultado` e
      `creditar_ponto_extra_do_resultado` (Resultado), o crédito do registro de coleta em
      `pontuacao/regra.py`, a presença em `aulas/regra.py` e a ocorrência em
      `ocorrencias_de_conduta/regra.py` (`RF-01-88`, PRD-01 §9)

## 2. Núcleo — o histórico pela data do fato

- [x] 2.1 `historico_de_pontuacao/regra.py`: `listar_lancamentos` ordena por
      `(prioridade, momento_do_fato, id)` decrescente, saldo anterior com prioridade 0, com
      cursor dos três valores e 422 para cursor sem eles; o item traz `momento_do_fato`
      (`RF-01-89`, design — decisão 3)
- [x] 2.2 `historico_de_pontuacao/rotas.py`: `LancamentoSaida` ganha `momento_do_fato`, e
      `registrado_em` continua (`RF-01-89`, design — decisão 6)

## 3. Tela — `comum/pontuacao`

- [x] 3.1 `comum/pontuacao/api.ts` e `HistoricoDePontuacao.tsx`: o tipo ganha `momento_do_fato`,
      e a linha de "Como chegou aqui" exibe a data do fato nas Apps 03, 05 e 09 (`RF-01-89`,
      `RF-02-116`, `RF-09-144`, `RF-05-104`)

## 4. Testes

- [x] 4.1 `backend/tests/test_historico_de_pontuacao.py`: Resultado lançado depois guarda a data
      do fato e a do registro; origem sem data própria repete o registro; presença, ocorrência
      e registro de coleta levam a data do fato deles; lançamento tardio entra na posição do
      fato; fato anterior à implantação não passa da linha de saldo anterior; paginação segue a
      ordem do fato sem repetir nem pular; cursor antigo recebe 422 (`RF-01-88`, `RF-01-89`)
- [x] 4.2 `comum/pontuacao/HistoricoDePontuacao.test.tsx`: a linha exibe a data do fato, não a
      do registro, quando as duas diferem (`RF-01-89`)

## 5. Documentação

- [x] 5.1 `openspec/cronograma-de-fatias.md`: a linha "Histórico pela data do fato" do bloco do
      PRD-01 passa a `implementado`, com o slug arquivado. Nada muda em `docs/`: a change aplica
      a convenção de data do PRD-01 §9 e `RF-01-88`/`RF-01-89` sem requisito novo, e a ordem
      pela data do fato lê "do mais recente ao mais antigo" de `RF-01-89` sob aquela convenção
