# Tasks

## 1. Camada comum

- [x] 1.1 Em `comum/api/cliente.ts`, `enviarParteComProgresso` devolve no 200/201 o total lido
      do denominador do `Content-Range` (`bytes a-b/T` e `bytes */T`), não `parte.size`
      (`RF-09-19`, design — decisão 1). Verifica: testes da 3.1.
- [x] 1.2 Criar `enviarArquivoEmPartes` em `comum/api/cliente.ts`, exportado por
      `comum/api/indice.ts`: partes de 5 MB, `posicaoInicial`, encerra em `concluido`, avança
      pela posição confirmada e informa progresso que não recua (`RF-09-19`, `RF-09-149`,
      `RF-05-40`, `RF-05-91`, design — decisões 2 e 3). Verifica: testes da 3.1.

## 2. Laços que passam a delegar

- [x] 2.1 `apps/app-09-mestre/src/trilhas/api.ts` — `enviarArquivo` delega ao laço comum,
      sem mudar a assinatura; sai o `TAMANHO_DA_PARTE` local (`RF-09-19`, `RF-09-149`).
      Verifica: `vitest run` da App 09 verde, sem mudança nas telas.
- [x] 2.2 `apps/app-05-guerreiro/src/api/criacaoOriginal.ts` — `enviarArquivo` delega ao laço
      comum (`RF-05-40`). Verifica: `vitest run` da App 05 verde.
- [x] 2.3 `comum/trilha/api.ts` (`enviarComprovacao`) e `comum/customizacao/api.ts` delegam
      ao laço comum (`RF-05-91`). Verifica: testes de `comum` verdes.

## 3. Testes

- [x] 3.1 Em `comum/api/cliente.test.ts`, com a `SessaoDeMentira`, que imita a sessão do
      Cloud Storage: arquivo de três partes cuja última responde 200 encerra com exatamente
      três `PUT`; arquivo de uma parte encerra num `PUT`; sondagem `bytes */T` respondida com
      200 devolve `T` e o laço não envia nada; retomada com 308 `Range` no meio continua da
      posição confirmada; 308 sem `Range` recomeça de 0; o progresso nunca recua (cenários de
      "O envio em partes termina quando o armazenamento confirma o arquivo", `RF-09-19`,
      `RF-09-149`, `RF-05-40`, `RF-05-91`).

## 4. Documentação

- [x] 4.1 Acrescentar no bloco do PRD-09 de `openspec/cronograma-de-fatias.md` a linha "—"
      "Envio em partes que termina", `em andamento` ao abrir e `implementado` com o slug ao
      arquivar. Nada em `docs/` muda: sem decisão nova nem requisito alterado.
