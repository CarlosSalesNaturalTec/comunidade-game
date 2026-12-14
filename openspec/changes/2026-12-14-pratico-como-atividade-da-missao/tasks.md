# Tasks

## 1. Núcleo — modelo e marca

- [ ] 1.1 Migração Alembic e modelo: `missao.atividade_do_pratico_id`, `desbloqueio_da_missao.equipe_id`
      e `desbloqueio_da_missao.aula_id`, nulos, sem migração de dado (`RF-09-155`, `RF-09-156`,
      `RN-09-69`)
- [ ] 1.2 `trilhas.regra.declarar_desafio_de_desbloqueio` e a rota: o prático declara a atividade
      marcada (da mesma missão, de trilha, não carimbada), o enunciado passa a ser o da atividade
      na leitura, quiz e marca se excluem, e atividade em equipe on-line é recusada com 422
      (`RF-09-26`, `RF-09-155`, `RN-09-70`)
- [ ] 1.3 Correção e remoção da atividade (`atividades`/`trilhas`): levar ao on-line a atividade em
      equipe marcada é recusado com 422; remover a marcada desfaz a marca (`RN-09-70`, `RF-09-155`)

## 2. Núcleo — declaração e julgamento

- [ ] 2.1 Prático legado sem marca: submissão e julgamento recusados com 422 e o motivo, a
      declaração que aguardava permanece (`RN-09-69`)
- [ ] 2.2 Declaração da equipe: rota `POST /v1/equipes/{id_da_equipe}/missoes/{id_da_missao}/desbloqueio`
      e o envio da mídia pela equipe, gravando a linha de cada integrante presente com a mesma
      comprovação; declaração individual de prático em equipe e da equipe em prático individual
      recusadas com 422 (`RF-04-85`, `RN-04-43`, `RF-09-156`)
- [ ] 2.3 `julgar_desafio_pratico` e rota da bancada: desfecho obrigatório no cumpriu, `Resultado`
      gravado na mesma transação com a comprovação como comprovante, aula da equipe ou
      `aula_de_referencia_da_comunidade`, 422 sem aula; julgamento da equipe num ato para todos os
      integrantes declarados; a pendência da bancada agrupa por equipe (`RF-09-117`, `RF-09-133`,
      `RF-09-156`, `RN-09-68`, `RN-09-71`, `RF-05-105`)
- [ ] 2.4 `resultados.regra.registrar_resultado` e `julgar_pratico_no_lancamento`: julgamento só
      na atividade marcada, recusado nas demais; o cumpriu não credita à parte (`RF-09-150`,
      `RN-09-65`, `RN-09-68`)
- [ ] 2.5 `pontuacao.regra`: sai `creditar_pontuacao_do_desbloqueio_pratico` e o valor de 5; a
      origem `desafio_pratico` do histórico fica para o já lançado (`RN-09-68`, saem `RF-09-135` e
      `RN-09-55`)

## 3. App 09 — Área do Mestre

- [ ] 3.1 `trilhas/DesafioDeDesbloqueio.tsx` e `api.ts`: no prático, escolha da atividade da missão
      no lugar do enunciado, sem as em equipe on-line, aviso de que o ponto é o da atividade e
      sinal da missão legada; pré-visualização com o enunciado da atividade (`RF-09-155`,
      `RN-09-69`, `RN-09-70`)
- [ ] 3.2 `turmas/TelaDeDesbloqueiosPendentes.tsx`: desfecho no cumpriu, texto dos vereditos sem os
      5 pontos, pendência da equipe julgada num ato (`RF-09-133`, `RF-09-156`, `RN-09-68`)
- [ ] 3.3 `turmas/LancamentoNaAula.tsx`: campos do julgamento só na atividade marcada
      (`RF-09-150`, `RN-09-65`)

## 4. App 01 — Aula presencial

- [ ] 4.1 Caminho das equipes (`trilhas/TelaDaProgramacao.tsx` e `api/`): entrega da comprovação do
      prático em equipe pelo aparelho da equipe, com critério, forma e aviso; percurso individual
      (`trilhas/TelaDeTrilhasDoGuerreiro.tsx`) encaminha à equipe sem oferecer envio (`RF-04-85`,
      `RN-04-43`, `RF-04-76`)

## 5. Testes

- [ ] 5.1 `backend/tests/test_desbloqueio_da_missao.py`: marca (grava, substitui, em equipe
      on-line recusada, remoção desfaz), legado recusado, declaração da equipe só para presentes,
      julgamento com desfecho e `Resultado` por integrante, acervo e kit de cada um, aula de
      referência e recusa sem aula, nenhum crédito de 5
- [ ] 5.2 `backend/tests/test_lancamento_por_atividade.py` e `test_lancamento_com_comprovante.py`:
      julgamento só na marcada, recusado nas demais, cumpriu credita só a tabela da atividade (o
      caso de 2026-12-14: 20 regulares e 10 extras, sem os 5)
- [ ] 5.3 App 09 (`trilhas/trilhas.test.tsx`, `turmas/TelaDeDesbloqueiosPendentes.test.tsx`,
      `turmas/turmas.test.tsx`): escolha da atividade, sinal do legado, desfecho exigido no
      cumpriu, julgamento só na atividade marcada
- [ ] 5.4 App 01 (`trilhas/trilhas.test.tsx`): entrega da equipe e encaminhamento do percurso
      individual

## 6. Documentação

- [ ] 6.1 Marcar as fatias 43 do PRD-09, 37 do PRD-04 e 19 do PRD-05 como implementadas em
      `openspec/cronograma-de-fatias.md`. Documentos-fonte, documento 09 e PRDs 04, 05 e 09 já
      foram atualizados antes da change; `docs/prds/index.md`, documento 99 e `nav` não mudam
