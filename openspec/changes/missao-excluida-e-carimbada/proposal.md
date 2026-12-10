# Proposal

## Why

Fatia **29 do PRD-09** (`openspec/cronograma-de-fatias.md`). Atende `RF-09-138`, `RF-09-139`,
`RN-09-56`, `RN-09-58`, `RN-09-59` e `RN-09-60`, criados pela decisão do fundador de
2026-11-05 (documento 09 §1, documento 03 §11, PRD-09 §§6.1, 7 e 9). Depende da fatia 28,
implementada.

Em "Minhas trilhas" a missão já se cria, se corrige e se move, mas não sai: a missão posta por
engano, duplicada ou que perdeu o sentido fica para sempre na trilha, no percurso do
Guerreiro(a) e nas travas de publicação. Não há `DELETE /v1/missoes/{id}`. Apagar a linha de
fato não é possível — treze tabelas apontam para `missao`, entre elas desbloqueio, submissão e
produção do Guerreiro(a) — e por isso o `RN-09-58` manda **carimbar**.

## What Changes

- **Nasce `DELETE /v1/missoes/{id}`** (`RF-09-138`), em qualquer situação da trilha e só pelo
  Mestre autor; o Admin recebe **403** (`RN-09-56`). A missão é **carimbada** (`removida_em`),
  nunca apagada, e as missões vigentes seguintes **sobem uma posição** (`RN-09-58`).
- **O que é da missão sai com ela.** A missão carimbada some de toda leitura de **autoria**
  (trilha do Mestre, trilha pública, duplicação, travas de publicação, cobertura ODS) e de
  **execução** (percurso, contagem de obrigatórias do progresso, retomadas, assistente).
  Conteúdo, bibliografia, desafio de desbloqueio, perguntas, etiquetas e desafio de coleta
  deixam de ser lidos por ela; as **atividades** vigentes dela são carimbadas no mesmo ato,
  com o tratamento que o `RN-09-47` já dá à atividade removida — zera a escolha corrente das
  equipes, e a exclusão é recusada enquanto houver **partida de quiz aberta** sobre alguma
  delas.
- **Nenhum fato novo nasce sobre a missão carimbada** (`RN-09-58`): submissão e comprovação
  do desafio de desbloqueio, produção, abertura de série de coleta e **registro de coleta nas
  séries já abertas, inclusive por sensor**, respondem 422. A escrita de autoria sobre ela
  (conteúdo, bibliografia, atividade, desafios, ODS, retomada, correção, movimento, nova
  exclusão) responde 404. A coleta em andamento para é decisão do fundador de 2026-12-10, em
  `/opsx:propose`, como aplicação do `RN-09-58`.
- **Os fatos ficam** (`RN-09-58`): leituras que partem de fato gravado — pontuação, Resultado,
  evolução, comprovação na vitrine, séries e registros publicados do território — seguem
  resolvendo a missão carimbada.
- **O pendente segue visível ao Mestre** (`RN-09-60`): entregas do prático a julgar,
  recompensa de marco a entregar e desafio extra da missão carimbada continuam na tela e se
  resolvem como antes.
- **Exclusão que deixa trilha publicada sem sondagem ou sem desafio de coleta a despublica**
  no mesmo ato (`RN-09-59`), reusando a despublicação da fatia 28, com motivo que nomeia a
  missão excluída e a trava.
- **A App 09 exclui a missão** na linha dela: confirmação em linha antes de excluir e, quando
  a trilha publicada vai sair do ar, a confirmação diz isso e qual trava fica faltando
  (`RF-09-139`).
- **Migração Alembic**: coluna `missao.removida_em`; a unicidade de posição e a de sondagem
  passam a valer só entre as vigentes.

**Fora do escopo.** O que o PRD-09 §3.2 já exclui: a trilha de auditoria das escritas do
Mestre (`RF-09-48`, Ciclo 02). Restaurar missão excluída não é requisito do PRD.

## Capabilities

### New Capabilities

Nenhuma.

### Modified Capabilities

- `trilha-e-missao`: a missão se exclui por carimbo, as seguintes sobem, as travas e a
  sequência contam só as vigentes, e a exclusão que quebra trava despublica a trilha.
- `atividade-de-trilha`: as atividades da missão excluída são carimbadas junto, com o mesmo
  tratamento do estado vivo da remoção da atividade.
- `desbloqueio-da-missao`: o percurso e o progresso ignoram a missão carimbada, e a
  submissão sobre ela é recusada; o pendente do prático segue julgável.
- `serie-de-coleta`: desafio de missão carimbada não aparece como disponível nem abre série.
- `registro-de-coleta`: série de desafio de missão carimbada não recebe registro novo.
- `area-do-mestre`: a linha da missão ganha Excluir, com confirmação e aviso de
  despublicação.

## Impact

- `backend/src/nucleo/trilhas/modelo.py` e revisão Alembic nova — `removida_em`, unicidades
  restritas às vigentes.
- `backend/src/nucleo/trilhas/regra.py` — `excluir_missao`, `missao_vigente`,
  `conferir_missao_vigente`, despublicação generalizada, filtros nas leituras.
- `backend/src/nucleo/trilhas/rotas.py` — `DELETE /missoes/{id}`; leitura de autoria por
  missão vigente.
- Leituras e escritas classificadas no design em `assistente`, `bibliografias`, `coletas`,
  `conteudos`, `desafios_extras`, `locais`, `ods`, `pontuacao`, `producoes`, `quiz` e
  `recompensas_de_marco`.
- `apps/app-09-mestre/src/trilhas/` — `api.ts`, `ListaDeMissoes.tsx`, `TelaDaTrilha.tsx`.
- Documentação, no mesmo PR: a situação da fatia 29 no cronograma; e, por ser aplicação nova
  do `RN-09-58`, uma frase no documento 03 §11 e no documento 09 §1 ("Correção, movimento e
  exclusão da missão") sobre a coleta em andamento.
