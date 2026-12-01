# Spec Delta

## MODIFIED Requirements

### Requirement: A implantação semeia a chave de cada aplicação do projeto, por ambiente

O núcleo SHALL emitir, na implantação, uma chave para cada aplicação do próprio projeto **em
cada ambiente** e, ao lado delas, a **chave própria do sensor de temperatura**, todas marcadas
com natureza "do projeto" e **sem prazo de apresentação de URL**. São oito aplicações e o
sensor em três ambientes — desenvolvimento, homologação e produção —, logo vinte e sete chaves.
A unicidade de uma chave vigente por aplicação e ambiente SHALL valer **apenas para as chaves
de natureza do projeto**: ela existe para garantir estas vinte e sete, e a chave de terceiro se
identifica pela solicitação que a originou. (`RF-01-54`, `RN-01-51`, documento 03 §§1, 1.13)

#### Scenario: Cada aplicação do projeto recebe a sua chave no ambiente

- **WHEN** a implantação de um ambiente é executada
- **THEN** existe uma chave vigente por aplicação do projeto naquele ambiente, cada uma
  identificando qual aplicação é e a qual ambiente pertence

#### Scenario: Chave do projeto não tem prazo de apresentação

- **WHEN** uma chave de natureza "do projeto" é conferida a qualquer tempo depois da emissão
- **THEN** ela segue vigente, sem cobrança de URL apresentada e sem revogação por decurso de
  prazo

#### Scenario: Chave de um ambiente não abre o outro

- **WHEN** uma chave semeada no ambiente de desenvolvimento é apresentada ao núcleo de produção
- **THEN** o núcleo de produção responde 401, como faria com uma chave desconhecida

#### Scenario: Chave de homologação não abre produção, nem a de produção abre homologação

- **WHEN** uma chave semeada no ambiente de homologação é apresentada ao núcleo de produção, ou
  uma de produção ao núcleo de homologação
- **THEN** o núcleo que a recebe responde 401, como faria com uma chave desconhecida

#### Scenario: Semear duas vezes não duplica a chave

- **WHEN** a implantação do mesmo ambiente é executada de novo
- **THEN** as chaves já vigentes daquele ambiente permanecem as mesmas, sem duplicata e sem
  invalidar as que as aplicações já carregam

#### Scenario: A unicidade não alcança a chave de terceiro

- **WHEN** duas chaves de terceiro vigentes existem no ambiente de produção declarando o mesmo
  nome de aplicação
- **THEN** o núcleo as mantém as duas, porque a unicidade por aplicação e ambiente vale só
  para as chaves do projeto

#### Scenario: O sensor de temperatura recebe a sua chave no ambiente

- **WHEN** a implantação de um ambiente é executada
- **THEN** existe, naquele ambiente, uma chave vigente do sensor de temperatura, de natureza
  "do projeto", distinta da chave de cada uma das oito aplicações

#### Scenario: Ambiente já semeado recebe só a chave do sensor

- **WHEN** a implantação é executada de novo num ambiente que já tem as chaves das oito
  aplicações e ainda não tem a do sensor
- **THEN** o núcleo emite apenas a chave do sensor, devolvendo o segredo dela uma única vez, e
  as oito chaves já vigentes permanecem as mesmas

#### Scenario: Revogar a chave do sensor não derruba nenhuma aplicação

- **WHEN** um Admin revoga a chave do sensor de temperatura de um ambiente
- **THEN** a chave de cada uma das oito aplicações daquele ambiente segue vigente e aceita

#### Scenario: Sensor grava medição com a chave dele e a credencial de dispositivo

- **WHEN** o sensor chama o registro de coleta com a chave do sensor e uma credencial de
  dispositivo vigente presa à série
- **THEN** o núcleo grava o registro com origem "sensor", como faria com a chave de qualquer
  aplicação do projeto (`RF-08-14`)
