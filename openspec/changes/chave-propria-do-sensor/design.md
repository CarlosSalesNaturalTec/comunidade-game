# Design

## Context

A semeadura das chaves do projeto já existe (`openspec/specs/chave-de-aplicacao/spec.md`,
requisito "A implantação semeia a chave de cada aplicação do projeto, por ambiente"): o comando
`python -m nucleo.cli` converge uma chave vigente por aplicação e ambiente, idempotente, e
imprime o segredo só das recém-criadas. A conferência da chave e a rota de registro de coleta
não distinguem aplicação: qualquer chave vigente do ambiente serve à credencial de dispositivo.
Esta fatia só acrescenta um nome ao que se semeia.

## Goals / Non-Goals

**Goals:** a chave do sensor nasce pela mesma semeadura, com os mesmos atributos das chaves das
aplicações, e os ambientes já semeados a recebem sem tocar nas oito existentes.

**Non-Goals:** entregar o segredo à App 09 ou ao `config.h` (fatia 42 do PRD-09); restringir
a chave do sensor à rota de registro — o PRD não pede, e a credencial de dispositivo já limita o
que o sensor faz (`RN-08-23`).

## Decisions

- **Identificador `sensor-de-temperatura`.** É o nome da pasta do firmware no documento 03 §1.2
  (`dispositivos/sensor-de-temperatura/`), pela mesma regra que dá às oito aplicações o nome da
  pasta delas (`app-01-aula-presencial` etc.).
  Descartado: `dispositivo-sensor-de-temperatura` — prefixo que nenhuma pasta usa.
- **Tupla própria para os dispositivos, ao lado de `APLICACOES_DO_PROJETO`.** A semeadura
  percorre as duas; `APLICACOES_DO_PROJETO` continua dizendo "as oito aplicações", que é o que o
  nome promete.
  Descartado: acrescentar o sensor a `APLICACOES_DO_PROJETO` — o sensor não é aplicação
  (documento 99 §6, invariante 1).
- **Mesma natureza "do projeto"**, sem campo novo no modelo nem migração: o `RF-01-54` revisto
  põe a chave do sensor na mesma faixa das aplicações do projeto.

## Risks / Trade-offs

- [O segredo da chave do sensor aparece uma única vez, na semeadura] → o `backend/README.md`
  manda anotá-lo; perdido, revoga-se e reemite-se (`RF-01-53`), sem efeito sobre as aplicações.
- [Rodando como Cloud Run Job, o segredo vai ao Cloud Logging] → mesmo tratamento já decidido
  para as chaves de frontend (documento 09, "Entrega dos segredos da semeadura"): a chave do
  sensor também é extraível da placa.

## Migration Plan

1. Merge em `main` publica o núcleo na homologação.
2. Rodar `python -m nucleo.cli` com `CG_AMBIENTE=homologacao`: sai só a chave
   `sensor-de-temperatura`; anotar o segredo.
3. Promover para produção e repetir com `CG_AMBIENTE=producao`.

Reverter o código não apaga a chave emitida; se for preciso, um Admin a revoga.
