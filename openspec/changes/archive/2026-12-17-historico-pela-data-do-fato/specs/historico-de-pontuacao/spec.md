## MODIFIED Requirements

### Requirement: Todo movimento de ponto grava um lançamento de pontuação

O núcleo SHALL gravar um **lançamento de pontuação** a cada crédito e a cada débito de ponto
regular e de ponto extra, **na mesma transação** do movimento: se o movimento não se grava, o
lançamento também não. O lançamento SHALL trazer o Guerreiro(a), a **conta** — regular ou
extra —, a **trilha ou o poder** da conta regular, a **data e hora do fato** que o causou, a **data e
hora do registro**, a **origem** e a referência ao fato que o causou.

A data do fato SHALL ser a que o fato de origem guarda, nunca substituída pela do registro: a do
Resultado, no resultado de atividade e no mérito dele; a da presença; a da ocorrência de
conduta; a do registro de coleta. Na origem que não tem data de fato própria — os estornos, a
partida de quiz, a criação original, o cuidado com o bem, a proposta adotada, a troca e o saldo
anterior —, o fato é o próprio registro, e as duas datas SHALL coincidir.

A origem SHALL ser uma destas: resultado de atividade, mérito do resultado, criação original,
partida de quiz, registro de coleta, estorno de registro de coleta, desafio prático de
desbloqueio, ocorrência de conduta, presença, estorno de presença, cuidado com o bem recebido,
proposta adotada, troca por recompensa avulsa e saldo anterior.

O **valor** do lançamento SHALL ser o que de fato moveu a conta: o débito que para em zero
registra só o que debitou. No ponto extra, o lançamento SHALL trazer separado o que moveu o
**acumulado** e o que moveu o **saldo disponível** — a troca move só o saldo. (`RF-01-88`,
`RN-01-67`, invariante 23 do documento 99 §6, 11 §5, PRD-01 §9)

#### Scenario: Resultado lançado grava o lançamento do crédito

- **WHEN** um Resultado "realizada" credita ponto regular numa trilha
- **THEN** nasce um lançamento da conta regular daquela trilha, com a origem "resultado de
  atividade", o valor creditado, a data do fato do Resultado e a data do registro

#### Scenario: Resultado lançado depois guarda a data do fato

- **WHEN** o Mestre lança em 16/12 um Resultado com momento do fato em 14/11
- **THEN** o lançamento guarda 14/11 como data do fato e 16/12 como data do registro

#### Scenario: Origem sem data de fato própria repete o registro

- **WHEN** uma troca por recompensa avulsa debita pontos extras
- **THEN** o lançamento guarda a mesma data e hora como fato e como registro

#### Scenario: Mérito grava dois lançamentos, um em cada conta

- **WHEN** um Resultado "realizada com mérito" credita ponto regular e ponto extra
- **THEN** nasce um lançamento na conta regular e outro na conta extra, cada um com o seu valor

#### Scenario: Ocorrência de conduta grava o débito

- **WHEN** uma ocorrência de conduta é lançada
- **THEN** nasce um lançamento de débito na conta regular da trilha da atividade, com a origem
  "ocorrência de conduta" e a referência à ocorrência

#### Scenario: Débito que para em zero registra o que debitou

- **WHEN** uma ocorrência de conduta de 5 pontos alcança uma trilha com 3 pontos
- **THEN** o lançamento registra o débito de 3, e o total da trilha fica em zero

#### Scenario: Troca move só o saldo disponível

- **WHEN** uma troca por recompensa avulsa debita 25 pontos extras
- **THEN** o lançamento registra 25 a menos no saldo disponível e nada no acumulado

#### Scenario: Estorno da presença move as duas contas

- **WHEN** uma presença anulada estorna 5 pontos extras de quem tem 2 de saldo disponível
- **THEN** o lançamento registra 5 a menos no acumulado e 2 a menos no saldo disponível

#### Scenario: Movimento recusado não deixa lançamento

- **WHEN** uma troca é recusada por saldo disponível insuficiente
- **THEN** nenhum lançamento é gravado

### Requirement: O histórico é servido com os saldos, do mais recente ao mais antigo

O núcleo SHALL servir o histórico de pontuação de um Guerreiro(a) **do lançamento de fato mais
recente ao de fato mais antigo**, ordenado pela data do fato, com a linha de saldo anterior
sempre no fim, paginado pelo contrato de listagem da API, e, junto, os **saldos**: o total
regular de cada trilha ou poder, com o nome dela, e as duas contas de ponto extra — acumulado e
saldo disponível. Cada lançamento SHALL vir com a data do fato, a data do registro, conta,
origem, valor, o nome da trilha ou do poder e, quando houver, o título do fato que o causou. As
aplicações SHALL exibir a **data do fato**. O lançamento de ocorrência de conduta
SHALL vir com o **motivo** enquanto ele estiver guardado; apagado o motivo no fim da guarda, o
lançamento SHALL seguir no histórico sem ele. (`RF-01-89`, `RF-09-144`, `RF-05-104`, 11 §5)

#### Scenario: O mais recente vem primeiro

- **WHEN** o histórico de um Guerreiro(a) com lançamentos em três datas é lido
- **THEN** os lançamentos vêm do mais recente ao mais antigo, com a linha de saldo anterior no
  fim

#### Scenario: Lançamento tardio entra na posição do fato

- **WHEN** um Resultado com momento do fato em 14/11 é lançado em 16/12, depois de uma presença
  de 21/11 já lançada
- **THEN** o histórico mostra a presença de 21/11 antes do Resultado de 14/11, e o Resultado com
  a data 14/11

#### Scenario: Fato anterior à implantação não passa da linha de saldo anterior

- **WHEN** um Resultado tem momento do fato anterior à data da linha de saldo anterior
- **THEN** a linha de saldo anterior continua a última do histórico

#### Scenario: A paginação segue a ordem do fato

- **WHEN** o histórico é lido em páginas
- **THEN** a sequência das páginas reproduz a ordem pela data do fato, sem repetir nem pular
  lançamento

#### Scenario: Os saldos acompanham o histórico

- **WHEN** o histórico é lido
- **THEN** a resposta traz o total regular de cada trilha ou poder e as duas contas de ponto
  extra, separadas

#### Scenario: A conduta vem com o motivo

- **WHEN** o histórico traz o lançamento de uma ocorrência de conduta cujo motivo está guardado
- **THEN** o lançamento vem com o motivo escrito pelo Mestre

#### Scenario: Motivo apagado não apaga o lançamento

- **WHEN** o motivo da ocorrência foi apagado no fim da guarda
- **THEN** o lançamento segue no histórico, com data, origem e valor, e sem motivo

#### Scenario: Guerreiro(a) sem pontuação tem histórico vazio

- **WHEN** o histórico de um Guerreiro(a) que nunca pontuou é lido
- **THEN** a resposta traz a lista vazia e os saldos em zero, sem erro
