# Design

## Context

Ver `proposal.md` — _Why_. A fatia aplica à missão o carimbo que a fatia 25 consolidou para a
atividade (`openspec/specs/atividade-de-trilha`: `removida_em`, `atividade_vigente`,
`conferir_atividade_vigente`) e reusa a despublicação da fatia 28
(`_despublicar_pela_correcao`, `openspec/specs/trilha-e-missao`). O que é novo:

- A posição da missão tem **unicidade adiável** (`uq_missao_trilha_id_posicao`) e a sondagem
  tem **índice único parcial** (`uq_missao_sondagem_por_trilha`). A carimbada guarda a posição
  e o `e_sondagem` que tinha, e precisa deixar de ocupá-los.
- `Missao` é lida em ~170 linhas de 32 módulos. Elas se classificam pelos mesmos três grupos da
  fatia 25 — autoria e execução, fato novo, leitura de fato gravado.
- A missão tem filhos com **estado vivo**: atividades (escolha corrente da equipe, partida de
  quiz aberta) e desafio de coleta (séries abertas, inclusive de sensor).

## Goals / Non-Goals

**Goals:** um predicado único de missão vigente, aplicado pelo critério de cada grupo; exclusão,
subida das seguintes, cascata nas atividades e despublicação numa transação só.

**Non-Goals:** restaurar missão excluída; carimbar conteúdo, bibliografia, perguntas, ODS ou
desafio de coleta — eles só são lidos pela missão, e somem com ela sem coluna própria.

## Decisions

1. **`Missao.removida_em`**, mesmo nome e semântica da atividade. Par de funções em
   `trilhas/regra.py`: `missao_vigente(consulta)` acrescenta `Missao.removida_em.is_(None)`;
   `conferir_missao_vigente(missao)` levanta 422 no fato novo. Nenhum módulo repete o
   `is_(None)` à mão.
2. **A unicidade de posição vira `EXCLUDE USING btree (trilha_id WITH =, posicao WITH =)
   WHERE (removida_em IS NULL) DEFERRABLE INITIALLY IMMEDIATE`**, nomeada
   `ex_missao_vigente_trilha_id_posicao`; `mover_missao` e `excluir_missao` adiam-na por esse
   nome. O índice da sondagem ganha `AND removida_em IS NULL`. _Descartado:_ índice único
   parcial — índice não é adiável, e o movimento depende do adiamento. _Descartado:_ mover a
   carimbada para posição negativa — valor inválido guardado para contornar a restrição.
3. **`excluir_missao` numa transação**, nesta ordem: autoria estrita (`RN-09-56`); recusa se
   houver partida de quiz aberta em atividade vigente da missão; anota as travas pendentes;
   carimba a missão; carimba as atividades vigentes dela e zera `Equipe.atividade_corrente_id`
   que as aponta (o trecho sai de `remover_atividade` para função reusada pelas duas);
   adia a unicidade e decrementa a posição das vigentes seguintes; reconfere as travas.
4. **Despublica só por trava nova**: se a trilha está publicada e há trava pendente depois que
   não havia antes. `_despublicar_pela_correcao` ganha o parâmetro do ato, e o motivo vira
   `A exclusão da missão "<título>" deixou a trilha sem <travas>. Corrija e publique de novo.`
   — a correção mantém o texto atual.
5. **Resposta do `DELETE`: 200 com `{missoes, situacao_da_trilha, motivo_da_situacao}`**, onde
   `missoes` são as que subiram, sem aninhados, como o movimento da fatia 28. _Descartado:_
   204 — a App 09 precisaria reler a trilha inteira para saber posições e situação.
6. **Escrita de autoria sobre carimbada responde 404.** Os `_obter_missao` de `trilhas`,
   `conteudos`, `bibliografias` e `quiz` e as buscas diretas de `ods`, `coletas`,
   `recompensas_de_marco` e `desafios_extras` passam a tratar a carimbada como inexistente.
   Correção e remoção dos filhos (conteúdo, atividade, pergunta) conferem a missão vigente na
   conferência de posse que já fazem. _Descartado:_ 422 — para o autor ela saiu da leitura;
   404 é o que ele já recebe de missão que não existe.
7. **Classificação das leituras** (as tarefas cobrem cada uma):
   - **autoria e execução — filtram por `missao_vigente`:** trilha do Mestre e pública
     (`trilhas/rotas.py`), `_travas_de_publicacao_pendentes`, `_conferir_sondagem`,
     `mover_missao`, `duplicar_trilha`, `derivar_percurso`, `consultar_progresso`,
     `pontuacao` na lista de obrigatórias, `missoes_desbloqueadas_pelo_guerreiro`,
     `retomadas_em_aberto_do_guerreiro`, `assistente`, `ods` na cobertura da trilha,
     `coletas.consultar_desafios_disponiveis` e `locais` na lista de desafios do local;
   - **fato novo — chamam `conferir_missao_vigente`:** submissão e comprovação do desbloqueio,
     produção, `abrir_serie_de_coleta` e `gravar_registro_de_coleta`;
   - **leitura de fato gravado — não filtram:** pontuação por Resultado, `resultados`,
     `equipes`, `painel_do_dia`, `aulas`, `necessidades`, `efetividade_do_apoio`,
     `cuidado_do_bem`, `vitrine`, `coletas` nas séries, histórico, leitura pública e lista do
     Admin, `listar_desbloqueios_praticos_pendentes`, `julgar_desafio_pratico` e a entrega de
     recompensa de marco (`RN-09-60`). Onde a leitura passa por atividade, o carimbo da
     atividade (decisão 3) já resolve a execução.
8. **A coleta em andamento para** (decisão do fundador, 2026-12-10): o registro em série de
   desafio de missão carimbada responde 422 também por credencial de dispositivo. Não se
   encerra a série nem se revoga a credencial — o estado da série continua derivado dos
   registros, e a recusa basta.
9. **Na App 09, Excluir fica na linha da missão** com a confirmação em linha `role="alert"` de
   `BlocoDeAtividades`, nunca `window.confirm`. O aviso de despublicação é decidido no cliente:
   trilha publicada e missão sondagem, ou única missão com desafio de coleta. `TelaDaTrilha`
   tira a missão, sobrepõe as posições devolvidas e aplica a situação e o motivo.

## Risks / Trade-offs

- [Leitura esquecida mostra missão excluída ou aceita fato sobre ela] → o predicado único e a
  classificação da decisão 7, item a item nas tarefas; módulo que lê `Missao` e não filtra
  declara em comentário que parte de fato gravado.
- [Sensor segue enviando e recebe 422 indefinidamente] → é o efeito decidido; a App 09 já
  permite revogar a credencial do sensor.
- [O progresso de quem estava perto de concluir muda] → a obrigatória excluída sai da conta,
  o que só aproxima a conclusão; nenhum fato é estornado.

## Migration Plan

Revisão Alembic nova: acrescenta `removida_em` (`nullable=True`); troca a unicidade de posição
pela exclusão parcial adiável; recria o índice da sondagem com o filtro das vigentes.
`downgrade` recusa rodar se houver missão carimbada — apagá-la viola as chaves de treze
tabelas, e mantê-la quebra a unicidade antiga —; sem carimbadas, desfaz as três mudanças.
