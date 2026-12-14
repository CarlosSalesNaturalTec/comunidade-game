# Design

## Context

O protocolo de envio já está em `openspec/specs/conteudo-da-missao` (sessão retomável do Cloud
Storage, `Content-Range`) e o envio de bytes pela camada em `camada-de-acesso-comum`. O
defeito e o mapa dos quatro laços estão em `proposal.md` — Why.

Respostas da sessão retomável que a camada precisa ler:

| Resposta | Significa                         | Posição seguinte                           |
| -------- | --------------------------------- | ------------------------------------------ |
| 308      | sessão aberta, recebeu `Range`    | fim do `Range` + 1 (sem `Range`: 0)        |
| 200/201  | arquivo inteiro gravado           | nenhuma — **encerra** (hoje: `parte.size`) |

O 200 vale também para qualquer `PUT` a sessão já concluída, inclusive a sondagem
`bytes */total`.

## Goals / Non-Goals

**Goals:** um só laço de envio, que encerra no 200/201 e não depende do tamanho da última
parte; a sondagem de sessão concluída aponta o total.

**Non-Goals:** mudar o tamanho da parte (5 MB), o protocolo, as rotas do núcleo ou as telas;
limpar arquivo órfão (proposal — fora do escopo).

## Decisions

1. **No 200/201, `bytesRecebidos` é o total**, lido do denominador do `Content-Range` enviado
   (`bytes a-b/TOTAL` ou `bytes */TOTAL`). Corrige a raiz para qualquer chamador, a sondagem
   inclusive. Descartada: devolver `posição + parte.size` — erra na sondagem, cuja parte é
   vazia.
2. **Laço único `enviarArquivoEmPartes` em `comum/api/cliente.ts`**, exportado por
   `comum/api/indice.ts`, com o `TAMANHO_DA_PARTE` de 5 MB e `posicaoInicial` para a retomada.
   Encerra em `concluido`, e só depois de 200/201: o laço não confia apenas em
   `posicao >= total`. As funções `enviarArquivo` (App 09 e App 05), `enviarComprovacao` e o
   laço da customização passam a delegar a ele, mantendo a assinatura. As telas não mudam.
   Descartada: corrigir os três laços no lugar — a cópia é a razão de o defeito existir em
   três sítios, e a customização já tinha a versão certa.
3. **O progresso só avança**: o laço informa `max(anterior, confirmado)`, para a barra não
   recuar quando o 308 confirma menos do que a parte enviada.

## Risks / Trade-offs

- [O armazenamento local de desenvolvimento responde diferente do Cloud Storage] → o teste
  cobre 308 com `Range`, 308 sem `Range` e 200; a rota local do núcleo já segue o mesmo
  protocolo (`conteudo-da-missao`).
- [Arquivo vazio: `total = 0`, o laço não roda] → comportamento atual mantido, sem mudança
  nesta change.

## Migration Plan

Só frontend. Publicar as Apps 05 e 09 depois do merge. O lançamento que não foi gravado
refaz-se pela tela, com novo envio.
