# Design

## Context

- A emissão já existe no núcleo (`openspec/specs/credencial-de-dispositivo/spec.md`):
  `POST /v1/credenciais/dispositivo` com série, identificador e trilha, conferindo a posse da
  trilha e recusando a segunda credencial ativa da série.
- A listagem de séries existe só para o coletor (`GET /v1/series-de-coleta/minhas`,
  `openspec/specs/serie-de-coleta/spec.md`).
- Na App 09, o desafio de coleta aparece em `ListaDeMissoes.tsx`, dentro do bloco "Desafios de
  coleta", com o tipo de coleta resolvido pela lista de tipos que a tela já carrega.
- O firmware (`docs/propostas/sensor-de-temperatura/firmware/include/config.exemplo.h`) define os
  nomes das macros do `config.h`.

## Goals / Non-Goals

**Goals:** o Mestre chega à série pelo desafio da própria trilha, emite a credencial e baixa um
`config.h` que compila sem edição além do Wi-Fi.

**Non-Goals:** revogação pela App 09; editar a série ou o desafio; compilar o firmware.

## Decisions

- **Rota `GET /v1/desafios-de-coleta/{id}/series` no módulo `coletas`**, com a posse conferida
  por `conferir_posse_da_trilha` sobre a trilha do desafio, a mesma régua da emissão. Cursor no
  par `(aberta_em, id)`, como `consultar_series_do_guerreiro`. O estado sai pela mesma apuração
  que a série do Guerreiro(a) já usa.
  Descartado: filtro por desafio em `/series-de-coleta` — essa rota é do coletor.
- **A credencial ativa vem como booleano** (`tem_credencial_ativa`), nunca o identificador nem o
  id da credencial: a tela só precisa saber se oferece a emissão.
- **O `config.h` é montado no navegador**, a partir de um modelo em TypeScript com as mesmas
  macros do `config.exemplo.h`, e baixado como _blob_. O núcleo não monta o arquivo porque não
  conhece o segredo da chave do sensor nem o endereço que a App 09 usa.
- **A chave do sensor vem de `VITE_CHAVE_DO_SENSOR`** (decisão do fundador nesta change), uma
  por ambiente, lida em `src/api/configuracao.ts`; o endereço, de `VITE_URL_DO_NUCLEO`, o mesmo
  que a App 09 chama.
  Descartado: o Mestre colar a chave a cada emissão.
- **O certificado raiz é constante no código**: GTS Root R1 e GTS Root R4, da Google Trust
  Services, que assinam os certificados do Firebase Hosting por onde o núcleo é servido. Os dois
  vão no mesmo bloco PEM, e o firmware carrega a lista inteira como âncoras.
  Descartado: variável de ambiente — o certificado é público e só muda com a hospedagem.
- **Identificador digitado pelo Mestre, sugerido "sensor-01"** (decisão do fundador nesta
  change); campo vazio não envia.
- **O segredo vive só no estado do componente da entrega**: monta o arquivo, oferece o botão de
  baixar e some quando a entrega fecha. Nada vai para `localStorage` nem para a tela.

## Risks / Trade-offs

- [Arquivo perdido antes de ir para a placa] → o PRD-09 não tem tela de revogação; o Admin
  revoga pela API (`RF-01-68`) até haver tela. Fica registrado no PR.
- [A chave do sensor fica legível no JavaScript da App 09] → como as chaves de todas as
  aplicações; sozinha ela só lê o que é público e não grava sem credencial de dispositivo.
- [O firmware nunca foi compilado com dois certificados no bloco] → a fatia do firmware testa em
  placa; se só um couber, troca-se a constante.
- [`CHAVE_DO_SENSOR` ainda não semeada] → o build sai com a chave vazia e o sensor recebe 401;
  semeia-se antes do teste de ponta a ponta na homologação.

## Migration Plan

1. Merge publica núcleo e App 09 na homologação.
2. Quando a chave do sensor for semeada, gravar o segredo dela como `CHAVE_DO_SENSOR` em cada
   _environment_ do GitHub e refazer o deploy da App 09.
