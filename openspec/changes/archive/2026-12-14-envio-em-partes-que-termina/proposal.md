# Proposal

PRD de origem: **PRD-09**, com o mesmo defeito no PRD-05. Correção de defeito, sem fatia
numerada — linha "—" no bloco do PRD-09 do `openspec/cronograma-de-fatias.md`, no precedente
de "Nick do Guerreiro(a) na tela da aula". Identificadores atendidos: `RF-09-19`, `RF-09-149`,
`RF-05-40`, `RF-05-91`. Relatado pelo fundador em 2026-12-14.

## Why

Em produção, o Mestre lançou um resultado com comprovante em vídeo `.mp4` de 30 MB (Minhas
turmas → Lançar resultado de uma atividade). Os bytes chegaram inteiros ao bucket, mas a tela
seguiu disparando `PUT` de 5 MB contra a sessão já concluída — todos com resposta 200 —
por minutos, sem fim. O lançamento nunca foi chamado: nenhum Resultado gravado, nada creditado
ao Guerreiro(a), nada no portfólio.

A causa está na camada comum: no 200/201 que fecha o envio, `enviarParteComProgresso` devolve
`bytesRecebidos` igual ao tamanho **da parte**, e três dos quatro laços de envio usam esse
número como **posição absoluta** sem olhar `concluido`. Arquivo de uma parte só (até 5 MB)
termina por coincidência; acima disso, entra em laço infinito. Atinge todo envio de mídia
acima de 5 MB:

| Laço                                                  | Fluxo                                                     |
| ----------------------------------------------------- | --------------------------------------------------------- |
| `apps/app-09-mestre/src/trilhas/api.ts`               | conteúdo da missão, imagem da pergunta, comprovante do lançamento |
| `apps/app-05-guerreiro/src/api/criacaoOriginal.ts`    | criação original da culminância                           |
| `comum/trilha/api.ts` (`enviarComprovacao`)           | comprovação do prático pelo Guerreiro(a)                  |
| `comum/customizacao/api.ts`                           | já trata `concluido` — não tem o defeito                  |

A sondagem de retomada (`bytes */total`) tem o mesmo erro: sessão já concluída responde 200, e
a parte vazia devolve `bytesRecebidos = 0`, mandando reenviar do zero.

## What Changes

- No 200/201, `enviarParteComProgresso` devolve como `bytesRecebidos` o **tamanho total** do
  arquivo, lido do `Content-Range` enviado — o que vale tanto para a última parte quanto para
  a sondagem de sessão já concluída.
- Os quatro laços dão lugar a **um** laço na camada comum, que encerra ao receber `concluido`
  e é o único a decidir a próxima posição. As funções de cada aplicação passam a delegar a
  ele, com a mesma assinatura para quem as chama.
- Teste do laço com arquivo de várias partes cuja última responde 200, e da sondagem de
  sessão já concluída.
- Só frontend: nenhuma rota, entidade ou migração no núcleo.

Fora do escopo:

- **O lançamento perdido não se recupera sozinho.** Nada foi gravado no núcleo — o envio
  só reserva um caminho no bucket —, então o Mestre lança de novo depois da correção, com
  novo envio.
- **O arquivo órfão do envio interrompido** segue no bucket. A limpeza de envio aberto e
  nunca referenciado não tem regra no PRD-09; fica como pergunta ao fundador, não nesta change.

## Capabilities

### New Capabilities

Nenhuma.

### Modified Capabilities

- `camada-de-acesso-comum`: ganha o requisito de que o envio em partes termina quando o
  armazenamento confirma o arquivo, e a retomada de sessão concluída não reenvia nada.

## Impact

- `comum/api/cliente.ts` e `comum/api/indice.ts` — correção do resultado e o laço único.
- `apps/app-09-mestre/src/trilhas/api.ts`, `apps/app-05-guerreiro/src/api/criacaoOriginal.ts`,
  `comum/trilha/api.ts`, `comum/customizacao/api.ts` — passam a delegar ao laço comum.
- Testes em `comum/api/cliente.test.ts`.
- `openspec/cronograma-de-fatias.md` — linha "—" no bloco do PRD-09.
- Nenhum documento de `docs/` muda: não há decisão nova nem requisito alterado.
