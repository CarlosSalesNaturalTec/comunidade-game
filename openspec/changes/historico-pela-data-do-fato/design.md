# Design

## Context

O histórico de pontuação está consolidado em `openspec/specs/historico-de-pontuacao/spec.md`. O
lançamento nasce em `historico_de_pontuacao.lancamento` pelos pontos de entrada de
`pontuacao.regra` (regular) e `ponto_extra.regra` (extra), e guarda só `registrado_em`
(`server_default now()`). Os fatos com data própria já usam o mixin `ComMomentoDoFato`
(`tempo.py`): `Resultado`, `Presenca`, `OcorrenciaDeConduta` e `RegistroDeColeta`. A tela é uma
só, `comum/pontuacao/HistoricoDePontuacao.tsx`, lida pelas Apps 03, 05 e 09.

## Goals / Non-Goals

**Goals:** o lançamento guarda a data do fato; o histórico a serve, a exibe e ordena por ela;
os lançamentos já gravados ganham a data do fato correta.

**Non-Goals:** mudar a data de fato dos fatos de origem; rota nova; mexer nos saldos.

## Decisions

1. **Coluna própria no lançamento, gravada na inserção.** `momento_do_fato timestamptz NOT NULL`
   em `lancamento_de_pontuacao`, com `server_default now()` — o mesmo instante do `registrado_em`
   na transação. Descartado: buscar a data no fato por `JOIN` na leitura — seis tabelas por
   origem, e o lançamento deixaria de ser autossuficiente.
2. **O chamador informa a data.** `lancar_movimento_regular`/`_extra` e os pontos de entrada
   `creditar_ponto_regular`, `debitar_ponto_regular`, `creditar_ponto_extra`,
   `debitar_ponto_extra` e `estornar_ponto_extra_da_presenca` ganham `momento_do_fato:
   datetime | None = None`; `None` deixa o `server_default`. Passam a data: resultado e mérito
   (`resultado.momento_do_fato`), presença (`presenca.momento_do_fato`), ocorrência de conduta
   (`ocorrencia.momento_do_fato`) e registro de coleta (`registro.momento_do_fato`). Os demais
   não passam: o fato deles é o próprio registro — inclusive os estornos, cujo fato é a
   invalidação ou a anulação, que acontece agora.
3. **Ordem: saldo anterior por último, depois data do fato, depois id.** Chave de ordenação
   `(prioridade, momento_do_fato, id)` decrescente, com `prioridade = 0` para `saldo_anterior` e
   `1` para o resto (`CASE`). O cursor passa a carregar os três valores; cursor sem eles é
   inválido e recusado com 422 pelo caminho que já existe. Decisão do fundador de 2026-12-17.
   Descartado: ordenar pelo registro e só exibir o fato — datas fora de ordem na tela.
4. **Índice novo.** `ix_lancamento_de_pontuacao_guerreiro_momento_do_fato` em
   `(guerreiro_id, momento_do_fato, id)` substitui o de `registrado_em`, que deixa de ser lido.
5. **Migração com preenchimento.** Adiciona a coluna anulável, preenche e depois torna
   `NOT NULL` com o `server_default`. Preenchimento: `registrado_em` em todos; depois, por
   `referencia_id`, a data do `resultado` (origens `resultado` e `merito_do_resultado`), da
   `presenca`, da `ocorrencia_de_conduta` e do `registro_de_coleta`. O gatilho de somente
   inserção é desligado com `ALTER TABLE … DISABLE TRIGGER` só em volta desses `UPDATE`, na
   mesma transação da migração: é mudança de esquema, não edição de lançamento — valor, conta e
   origem não são tocados (`RN-01-67`). O `downgrade` remove a coluna e recria o índice antigo.
6. **API e tela.** `LancamentoSaida` ganha `momento_do_fato`, e `registrado_em` continua. O tipo
   em `comum/pontuacao/api.ts` ganha o campo, e a tela formata `momento_do_fato`.

## Risks / Trade-offs

- [Cursor antigo vira 422] → a tela pede a primeira página de novo ao abrir a ficha; nenhum
  cursor é guardado entre visitas.
- [`referencia_id` apontando para fato inexistente] → o preenchimento usa `UPDATE … FROM`, e o
  lançamento sem par fica com `registrado_em`, como as origens sem data própria.
- [Gatilho desligado na migração] → restrito aos `UPDATE` do preenchimento e religado antes do
  fim do `upgrade`; o teste de imutabilidade continua passando depois dela.
