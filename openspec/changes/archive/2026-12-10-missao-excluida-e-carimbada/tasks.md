# Tasks

## 1. Núcleo — modelo e migração

- [x] 1.1 `Missao.removida_em` em `backend/src/nucleo/trilhas/modelo.py`; a unicidade de
      posição vira a exclusão parcial adiável `ex_missao_vigente_trilha_id_posicao` e o índice
      da sondagem ganha o filtro das vigentes; revisão Alembic com o `downgrade` que recusa
      rodar havendo carimbada (`RN-09-58`, design — decisão 2 e Migration Plan).
      Verificação: `alembic upgrade head` e `downgrade -1` sem carimbada; `uv run pytest
      tests/test_missao.py tests/test_missao_movida.py -x` segue verde.

## 2. Núcleo — exclusão

- [x] 2.1 `missao_vigente` e `conferir_missao_vigente` em `trilhas/regra.py`; `mover_missao`
      adia a restrição pelo nome novo e escolhe a vizinha entre vigentes; `_conferir_sondagem`
      e `_travas_de_publicacao_pendentes` contam só vigentes (`RN-09-58`, `RF-09-06`,
      `RF-09-07`).
- [x] 2.2 Extrair de `remover_atividade` a recusa por partida aberta e o zeramento da escolha
      corrente da equipe, para a atividade e para a lista de atividades da missão; e
      `_despublicar_pela_correcao` recebe o ato, com o motivo da exclusão (`RN-09-47`,
      `RN-09-59`, design — decisões 3 e 4). Verificação: `uv run pytest
      tests/test_missao_corrigida.py tests/test_atividade.py -x` segue verde.
- [x] 2.3 `excluir_missao` em `trilhas/regra.py` na ordem da decisão 3: autoria estrita,
      recusa por partida aberta, carimbo da missão e das atividades vigentes, subida das
      seguintes, despublicação por trava nova (`RF-09-138`, `RN-09-56`, `RN-09-58`,
      `RN-09-59`).
- [x] 2.4 `DELETE /v1/missoes/{id}` em `trilhas/rotas.py`, resposta `{missoes,
      situacao_da_trilha, motivo_da_situacao}`; `_obter_missao` de `trilhas`, `conteudos`,
      `bibliografias` e `quiz`, as buscas de `ods`, `coletas`, `recompensas_de_marco` e
      `desafios_extras`, e as conferências de posse de conteúdo, atividade e pergunta tratam a
      carimbada como 404 (`RF-09-138`, `RN-09-58`, design — decisões 5 e 6).

## 3. Núcleo — leituras e fatos novos

- [x] 3.1 Autoria: trilha do Mestre e pública em `trilhas/rotas.py`, `duplicar_trilha` e a
      cobertura ODS em `ods/regra.py` filtram por `missao_vigente` (`RN-09-58`).
- [x] 3.2 Execução: `derivar_percurso`, `consultar_progresso`,
      `missoes_desbloqueadas_pelo_guerreiro`, `retomadas_em_aberto_do_guerreiro`, a lista de
      obrigatórias de `pontuacao/regra.py`, `assistente/regra.py`,
      `coletas.consultar_desafios_disponiveis` filtram por `missao_vigente` (`RN-09-58`).
      No apply: `locais/regra.py` só lê `Missao` na fila de solicitações de local — fato
      gravado, fica sem filtro.
- [x] 3.3 Fato novo: submissão e comprovação do desbloqueio em `trilhas/regra.py`, produção em
      `producoes/regra.py`, `abrir_serie_de_coleta` e `gravar_registro_de_coleta` chamam
      `conferir_missao_vigente` (`RN-09-58`; coleta em andamento, decisão do fundador de
      2026-12-10).
- [x] 3.4 Leitura de fato gravado: nos módulos do terceiro grupo da decisão 7 que leem
      `Missao` sem filtrar, um comentário curto declara que partem de fato gravado; confirmar
      que `listar_desbloqueios_praticos_pendentes`, `julgar_desafio_pratico`, a entrega de
      recompensa de marco e o desafio extra do Mestre seguem resolvendo a carimbada
      (`RN-09-60`).

## 4. Núcleo — testes

- [x] 4.1 `backend/tests/test_missao_excluida.py` — exclusão e posições: carimbo em rascunho e
      publicada; 403 para outro Mestre e Admin; 404 para repetida; seguintes sobem e
      anteriores ficam; posição liberada volta a ser usável; nova sondagem depois de excluir a
      antiga; escrita de autoria sobre a carimbada responde 404; a duplicação não a copia
      (`RF-09-138`, `RN-09-56`, `RN-09-58`). Verificação: `uv run pytest
      tests/test_missao_excluida.py -x`.
- [x] 4.2 No mesmo arquivo — cascata e despublicação: atividades carimbadas junto e Resultado
      intacto; escolha corrente zerada; partida aberta recusa sem alterar nada; excluir a
      sondagem ou a única missão com coleta em publicada despublica com Mestre autor e motivo;
      missão comum não despublica; rascunho não muda; publicação recusa coleta só em
      carimbada (`RN-09-47`, `RN-09-58`, `RN-09-59`).
- [x] 4.3 No mesmo arquivo — execução e fatos: percurso pula a carimbada; progresso conta só
      obrigatórias vigentes; desbloqueio cumprido e pontos ficam; submissão e produção 422;
      desafio some dos disponíveis; série nova 422; registro manual e por sensor 422 sem
      crédito; registros anteriores e leitura pública ficam; prático pendente segue na fila e o
      julgamento que cumpriu credita os 5 pontos (`RN-09-58`, `RN-09-60`).

## 5. App 09

- [x] 5.1 `excluirMissao` em `apps/app-09-mestre/src/trilhas/api.ts`; Excluir na linha da missão
      em `ListaDeMissoes.tsx`, com confirmação em linha, aviso de despublicação para sondagem
      ou única missão com coleta em trilha publicada, e recusa por partida aberta em linguagem
      simples; `TelaDaTrilha.tsx` tira a missão, sobrepõe as posições e aplica situação e
      motivo (`RF-09-138`, `RF-09-139`, design — decisão 9).
- [x] 5.2 Testes em `src/trilhas/trilhas.test.tsx`: cancelar não exclui; confirmar tira a
      missão e sobe as seguintes; aviso aparece só nos dois casos; trilha despublicada com o
      motivo depois da exclusão; recusa por partida aberta mantém a missão (`RF-09-138`,
      `RF-09-139`). Verificação: `vitest run src/trilhas/trilhas.test.tsx`.

## 6. Documentação

- [x] 6.1 `openspec/cronograma-de-fatias.md`: a fatia 29 vira `implementado`, com o slug da
      change. Documento 03 §11 e documento 09 §1 ("Correção, movimento e exclusão da missão"):
      uma frase cada — a coleta da missão excluída para, sem série nova nem registro novo
      (decisão do fundador de 2026-12-10). PRD-09, `docs/prds/index.md`, documento 99 e `nav`
      não mudam.
