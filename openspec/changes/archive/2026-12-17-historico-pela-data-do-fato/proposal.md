# Proposal

**PRD de origem:** PRD-01 (Backend API), com a leitura que as Apps 03, 05 e 09 fazem dele.
**Fatia:** linha "Histórico pela data do fato" do bloco do PRD-01 no
`openspec/cronograma-de-fatias.md` — correção de defeito, sem requisito novo.
**Atende:** `RF-01-88`, `RF-01-89`, aplicando a convenção "Data e hora" do PRD-01 §9.

## Why

Na App 09, o Mestre lança o Resultado com o **momento do fato** (14/11/2026, 17:00), mas a ficha
do Guerreiro(a) na App 03, em "Como chegou aqui", mostra **16/12/2026, 17:15** — o instante do
lançamento. O lançamento de pontuação guarda só `registrado_em`, e o histórico exibe e ordena por
ele. Isso contraria o PRD-01 §9: "a data do fato nunca é substituída pela do registro". O mesmo
vale para presença, ocorrência de conduta e registro de coleta, que também têm data do fato.

## What Changes

- O lançamento de pontuação passa a guardar o **momento do fato** que o causou, ao lado do
  momento do registro, que continua gravado (`RF-01-88`).
  - Resultado e mérito do resultado: o momento do fato do Resultado.
  - Presença: o momento do fato da presença.
  - Ocorrência de conduta: o momento do fato da ocorrência.
  - Registro de coleta: o momento do fato do registro.
  - Origens sem data de fato própria — estornos, partida de quiz, criação original, cuidado
    com o bem, proposta adotada, troca, saldo anterior —: o fato é o próprio registro, e as duas
    datas coincidem.
- Migração preenche o momento do fato dos lançamentos já gravados a partir do fato referenciado;
  sem fato com data própria, copia o momento do registro.
- O histórico passa a vir **do fato mais recente ao mais antigo**, com a linha de saldo anterior
  sempre no fim, e cada item traz `momento_do_fato` (`RF-01-89`). Decisão do fundador de
  2026-12-17.
- O componente compartilhado `comum/pontuacao` exibe a data do fato — corrige de uma vez as
  fichas das Apps 03, 05 e 09.

## Capabilities

### New Capabilities

Nenhuma.

### Modified Capabilities

- `historico-de-pontuacao`: o lançamento traz a data do fato, e o histórico é exibido e ordenado
  por ela.

## Impact

- **Núcleo:** `historico_de_pontuacao` (modelo, lançamento, regra, rotas); os pontos de entrada
  de crédito e débito em `pontuacao` e `ponto_extra`, e os chamadores com data do fato
  (`resultados`, `aulas`, `ocorrencias_de_conduta`, `pontuacao` na coleta).
- **Banco:** migração Alembic — coluna `momento_do_fato` em `lancamento_de_pontuacao`,
  preenchimento dos lançamentos existentes e índice de leitura novo. O gatilho de somente
  inserção é suspenso só durante o preenchimento, dentro da migração.
- **API:** `LancamentoSaida` ganha `momento_do_fato`; `registrado_em` continua. O cursor de
  paginação muda de forma — cursor antigo é recusado com 422, como qualquer cursor inválido.
- **Frontend:** `comum/pontuacao` (tipo e exibição). Sem mudança nas Apps.
- **Fora do escopo:** o que o PRD-01 §3.2 já exclui; nenhuma rota nova.
