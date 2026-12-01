# Tasks

## 1. Decisão nova nos documentos

- [ ] 1.1 Gravar a listagem das séries pelo Mestre autor no documento 03 §1.1 (bullet do sensor) e
  na linha "Sensor de temperatura do território" do documento 09 §1, com a data de 2026-12-01
  (`RF-09-154`). Verificação: `npm run lint` e `mkdocs build --strict` sem erro.
- [ ] 1.2 No PRD-09: `RF-09-154` em §6.4, a rota `GET /v1/desafios-de-coleta/{id}/series` em §9,
  a nota em "Decisões de 2026-12-01" (§13), a linha em §15 e a versão v11; no documento 99 §8,
  `RF-09-154` no parágrafo do sensor (`RF-09-152`, `RF-09-153`, `RF-09-154`, `RN-09-67`).
  Verificação: mesma da 1.1.

## 2. Núcleo — séries do desafio

- [ ] 2.1 Em `backend/src/nucleo/coletas/regra.py`, `consultar_series_do_desafio`: posse por
  `conferir_posse_da_trilha` (Admin passa), 404 para desafio inexistente, cursor em
  `(aberta_em, id)`, estado por `apurar_estado_da_serie`, nick do coletor, rótulo do local e
  `tem_credencial_ativa` (`RF-09-154`, `RN-01-53`). Verificação: tarefa 2.3.
- [ ] 2.2 Em `backend/src/nucleo/coletas/rotas.py`, `GET /v1/desafios-de-coleta/{id}/series` com o
  contrato de listagem e a saída `SerieDoDesafioSaida` (`RF-09-154`). Verificação: tarefa 2.3.
- [ ] 2.3 Testes em `backend/tests/test_series_do_desafio.py`: o Mestre autor vê as séries com
  nick, local, estado e abertura; série com credencial ativa vem marcada; Admin vê; outro Mestre
  e Guerreiro(a) recebem 403; desafio inexistente, 404; paginação por cursor (`RF-09-154`,
  `RN-01-53`). Verificação: `uv run pytest tests/test_series_do_desafio.py -x` verde.

## 3. App 09 — séries, emissão e `config.h`

- [ ] 3.1 Em `apps/app-09-mestre/src/api/configuracao.ts` e `.env.example`, `CHAVE_DO_SENSOR` a
  partir de `VITE_CHAVE_DO_SENSOR`; em `.github/workflows/app-09-deploy.yml`, a variável a partir
  do segredo `CHAVE_DO_SENSOR` do _environment_ (`RF-09-153`). Verificação: `vite-env.d.ts`
  tipado e build sem erro.
- [ ] 3.2 Em `apps/app-09-mestre/src/trilhas/api.ts`, `consultarSeriesDoDesafio` e
  `emitirCredencialDoSensor` (`RF-09-152`, `RF-09-154`). Verificação: tarefa 3.5.
- [ ] 3.3 Em `apps/app-09-mestre/src/trilhas/configDoSensor.ts`, `montarConfigDoSensor`: o
  `config.h` com as macros do `config.exemplo.h`, Wi-Fi em branco, unidade do tipo de coleta e o
  bloco PEM com GTS Root R1 e R4 (`RF-09-153`). Verificação: tarefa 3.5.
- [ ] 3.4 Em `apps/app-09-mestre/src/trilhas/SeriesDoDesafio.tsx`, ligado a cada desafio em
  `ListaDeMissoes.tsx`: a lista das séries, a emissão com o identificador sugerido "sensor-01" e
  a entrega do arquivo, com o segredo só no estado da entrega e a série marcada como "sensor
  ativo" ao fechar (`RF-09-152`, `RF-09-153`, `RF-09-154`, `RN-09-67`). Verificação: tarefa 3.5.
- [ ] 3.5 Testes em `apps/app-09-mestre/src/trilhas/SeriesDoDesafio.test.tsx`, cobrindo os
  cenários do delta de `area-do-mestre`: lista com nick, local e estado; desafio sem série;
  emissão chama o núcleo com série, identificador e trilha; série com sensor ativo não oferece
  emissão; identificador vazio não envia; o arquivo traz endereço, chave, credencial, série,
  unidade e certificado, com Wi-Fi em branco; nenhum texto da tela contém o segredo; fechada a
  entrega, o arquivo não volta; recusa do núcleo aparece na tela (`RF-09-152`, `RF-09-153`,
  `RF-09-154`, `RN-09-67`). Verificação: `npx vitest run src/trilhas/SeriesDoDesafio.test.tsx`
  verde.

## 4. Fechamento

- [ ] 4.1 Marcar a fatia 42 do PRD-09 como implementada em `openspec/cronograma-de-fatias.md`,
  com o slug, e acrescentar `RF-09-154` ao recorte. `docs/prds/index.md` não muda (PRD-09 segue
  aprovado). Verificação: linha do cronograma.

## Workflow follow-up

- Quando a chave do sensor for semeada: gravar o segredo como `CHAVE_DO_SENSOR` em cada
  _environment_ do GitHub e refazer o deploy da App 09.
