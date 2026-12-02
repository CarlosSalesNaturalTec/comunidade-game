# Proposal

**PRD-09 — Área do Mestre (App 09)**, fatia **42** do `openspec/cronograma-de-fatias.md`
("Credencial do sensor e arquivo de configuração"). Atende `RF-09-152`, `RF-09-153`,
`RN-09-67` e `RF-09-154` (novo). Decisões do fundador de 2026-12-01: documento 09 §1, linha
"Sensor de temperatura do território", e, nesta change, a listagem das séries do desafio pelo
Mestre autor.

## Why

O sensor de temperatura só grava medição com a chave do sensor (já semeada, fatia do PRD-01) e
uma credencial de dispositivo presa à série do Guerreiro(a). O núcleo emite a credencial desde
o PRD-01 (`RF-01-67`), mas o Mestre não tem tela para isso nem como encontrar a série: hoje só o
próprio Guerreiro(a) lista as suas séries. Sem esta fatia, o `config.h` teria de ser montado à
mão, com segredo copiado e UUID digitado.

## What Changes

- **Decisão nova, gravada nos documentos antes do código** (fundador, 2026-12-01): o Mestre
  autor do desafio de coleta lista as séries abertas nele, com o nick do Guerreiro(a), o local e
  o estado — `RF-09-154`. Entra no documento 03 §1.1, na linha do documento 09, no PRD-09 (§6.4,
  §9, §13 e §15) e no documento 99 §8.
- **Núcleo**: nasce `GET /v1/desafios-de-coleta/{id}/series`, restrita ao Mestre autor do
  desafio e ao Admin, paginada pelo contrato de listagem, e que diz se a série já tem credencial
  de dispositivo ativa (`RF-09-154`, `RN-01-53`).
- **App 09**: no desafio de coleta da trilha, a lista das séries; em cada uma, "Emitir credencial
  do sensor" pede o identificador do aparelho e entrega o `config.h` preenchido — endereço do
  núcleo, chave do sensor, credencial, série, unidade e certificado raiz —, faltando só o Wi-Fi
  (`RF-09-152`, `RF-09-153`).
- O segredo vai só para o arquivo: a tela não o exibe e não o guarda depois de fechada
  (`RN-09-67`).
- **Implantação da App 09**: a chave do sensor entra no build por variável de ambiente, por
  ambiente, como a chave da própria App 09.

## Capabilities

### New Capabilities

Nenhuma.

### Modified Capabilities

- `serie-de-coleta`: requisito novo — o Mestre autor do desafio (e o Admin) lista as séries
  abertas nele (`RF-09-154`).
- `area-do-mestre`: requisitos novos — a lista das séries no desafio de coleta, a emissão da
  credencial do sensor com a entrega do `config.h` e o segredo que só existe no arquivo
  (`RF-09-152`, `RF-09-153`, `RF-09-154`, `RN-09-67`).

## Fora do escopo

- Revogar a credencial pela App 09: a rota existe (`RF-01-68`), mas o PRD-09 não pede tela.
- O firmware em `dispositivos/` e o teste em placa: fatia do PRD-08.
- A tela de amostragem semanal de coleta (`RF-09-35`): Ciclo 02 (PRD-09 §14).

## Impact

- Documentos: 03 §1.1, 09 §1, 99 §8 e PRD-09.
- Núcleo: `backend/src/nucleo/coletas/` (regra e rota novas) e testes.
- App 09: `apps/app-09-mestre/src/trilhas/` (lista, emissão, geração do `config.h`),
  `src/api/configuracao.ts`, `.env.example` e testes.
- `.github/workflows/app-09-deploy.yml`: `VITE_CHAVE_DO_SENSOR` a partir do segredo
  `CHAVE_DO_SENSOR` de cada _environment_ do GitHub. Até a semeadura da chave do sensor, o
  arquivo sai com a chave vazia e o sensor recebe 401.
