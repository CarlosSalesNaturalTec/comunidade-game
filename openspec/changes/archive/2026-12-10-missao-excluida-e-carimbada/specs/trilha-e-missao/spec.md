# Spec Delta

## ADDED Requirements

### Requirement: O Mestre autor exclui a missão, carimbando-a

O núcleo SHALL aceitar do **Mestre autor da trilha** a exclusão de uma missão, em **qualquer
situação da trilha**, **carimbando-a**: ela SHALL sair de toda leitura de autoria e de
execução e SHALL permanecer guardada, porque fatos do Guerreiro(a) a apontam. Outro Mestre e o
**Admin** SHALL receber **403**; missão inexistente ou já excluída SHALL responder **404**.
(`RF-09-138`, `RN-09-56`, `RN-09-58`)

#### Scenario: A missão excluída sai da trilha do Mestre e da pública

- **WHEN** o Mestre autor exclui uma missão
- **THEN** ela deixa de aparecer na leitura da trilha do Mestre e na leitura pública da trilha

#### Scenario: A exclusão alcança a trilha publicada

- **WHEN** o Mestre autor exclui uma missão comum de trilha publicada que segue com sondagem e
  desafio de coleta em outras missões
- **THEN** o núcleo carimba a missão, e a trilha permanece publicada

#### Scenario: Os fatos que apontam a missão ficam guardados

- **WHEN** o Mestre autor exclui uma missão que já tem desbloqueio cumprido, submissão e
  produção de Guerreiros(as)
- **THEN** os desbloqueios, submissões, produções e os pontos creditados permanecem como
  estavam

#### Scenario: Admin não exclui missão

- **WHEN** um Admin exclui uma missão
- **THEN** o núcleo responde **403** e nada é alterado

#### Scenario: Mestre que não é o autor é recusado

- **WHEN** um Mestre que não é o autor da trilha exclui uma missão dela
- **THEN** o núcleo responde **403** e nada é alterado

#### Scenario: Missão já excluída não se exclui de novo

- **WHEN** o Mestre autor exclui uma missão já carimbada
- **THEN** o núcleo responde **404**

### Requirement: As missões seguintes à excluída sobem uma posição

Na mesma operação da exclusão, cada missão **vigente** de posição maior que a da excluída SHALL
subir **uma** posição; as anteriores SHALL ficar como estavam. A resposta SHALL trazer as
missões cuja posição mudou, a situação da trilha e o motivo da situação. (`RN-09-58`)

#### Scenario: As seguintes sobem e as anteriores ficam

- **WHEN** o Mestre autor exclui a missão da posição 2 de uma trilha com missões nas posições
  1, 2, 3 e 4
- **THEN** as missões das posições 3 e 4 passam às posições 2 e 3, e a da posição 1 fica onde
  estava

#### Scenario: A posição liberada volta a ser usável

- **WHEN** o Mestre autor exclui a última missão da trilha e cria uma missão nova na posição
  que ela ocupava
- **THEN** o núcleo aceita a missão nova

### Requirement: A missão excluída não recebe escrita de autoria

Toda escrita de autoria que parte de uma missão carimbada — correção, movimento, conteúdo,
bibliografia, atividade, desafio de desbloqueio e suas perguntas, desafio de coleta, recompensa
de marco, desafio extra, etiqueta ODS e cadência de retomada — SHALL responder **404**, como
missão inexistente. (`RN-09-58`)

#### Scenario: Conteúdo novo em missão excluída é recusado

- **WHEN** o Mestre autor cria um conteúdo numa missão que já excluiu
- **THEN** o núcleo responde **404** e nada é gravado

#### Scenario: Missão excluída não se move

- **WHEN** o Mestre autor move para cima uma missão que já excluiu
- **THEN** o núcleo responde **404**

### Requirement: Sondagem, sequência e travas contam só as missões vigentes

A unicidade de posição na trilha, a unicidade da sondagem, a vizinha do movimento, as travas
de publicação, a cobertura ODS da trilha e a duplicação da trilha SHALL considerar só as
missões **vigentes**; a carimbada NEVER SHALL contar. (`RN-09-58`, `RF-09-06`, `RF-09-07`)

#### Scenario: Sondagem excluída deixa a trilha declarar outra

- **WHEN** o Mestre autor exclui a sondagem e declara outra missão como sondagem na primeira
  posição
- **THEN** o núcleo aceita a nova sondagem

#### Scenario: Desafio de coleta de missão excluída não satisfaz a trava

- **WHEN** o Mestre autor publica uma trilha em rascunho cujo único desafio de coleta está numa
  missão excluída
- **THEN** o núcleo recusa a publicação nomeando a trava do desafio de coleta

#### Scenario: A duplicação não copia missão excluída

- **WHEN** um Mestre duplica uma trilha que tem uma missão excluída
- **THEN** a trilha nova não traz a missão excluída nem o que pertencia a ela

### Requirement: A exclusão que tira trava da trilha publicada a despublica

A exclusão que deixa trilha **publicada** sem sondagem ou sem desafio de coleta SHALL ser
aceita e SHALL **despublicar** a trilha no mesmo ato, com o **Mestre autor** como autor da
situação e motivo gerado pelo núcleo que nomeia a missão excluída e a trava que falta. Trilha
publicada cujas travas seguem cumpridas NEVER SHALL ser despublicada pela exclusão; trilha em
rascunho ou despublicada NEVER SHALL mudar de situação. (`RN-09-59`)

#### Scenario: Excluir a sondagem despublica

- **WHEN** o Mestre autor exclui a sondagem de uma trilha publicada
- **THEN** a trilha passa a despublicada, o autor da situação é o Mestre e o motivo nomeia a
  missão excluída e a missão de sondagem como trava

#### Scenario: Excluir a missão do único desafio de coleta despublica

- **WHEN** o Mestre autor exclui, numa trilha publicada, a única missão que tem desafio de
  coleta
- **THEN** a trilha passa a despublicada e o motivo nomeia o desafio de coleta como trava

#### Scenario: Trilha em rascunho não muda de situação

- **WHEN** o Mestre autor exclui a sondagem de uma trilha em rascunho
- **THEN** o núcleo carimba a missão e a trilha segue em rascunho
