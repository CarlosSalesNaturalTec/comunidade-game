## ADDED Requirements

### Requirement: A App 09 marca a atividade da missão como prático

No desafio de desbloqueio em forma de prático, a App 09 SHALL oferecer ao Mestre autor a
**escolha de uma atividade da missão** como o prático, em lugar do enunciado escrito à parte, e
SHALL mostrar o título e a descrição dela como o que o Guerreiro(a) vai ler. Missão sem atividade
SHALL dizer que é preciso cadastrar uma antes. Atividade em equipe de formato on-line NEVER SHALL
ser oferecida, e a tela SHALL dizer que o prático em equipe é presencial. A tela SHALL dizer que o
ponto do prático é o da atividade e que lançar o resultado dela é o julgamento. Missão com prático
declarado à parte, sem atividade marcada, SHALL ser sinalizada para que o Mestre a marque.
(`RF-09-155`, `RN-09-69`, `RN-09-70`)

#### Scenario: O Mestre escolhe a atividade do prático

- **WHEN** o Mestre autor escolhe prático no desafio de uma missão com duas atividades
- **THEN** a tela lista as duas para ele marcar uma, e mostra o título e a descrição da marcada
  como enunciado

#### Scenario: Prático antigo é sinalizado

- **WHEN** o Mestre autor abre uma missão com prático declarado antes desta regra
- **THEN** a tela avisa que a atividade do prático precisa ser marcada, e que até lá a entrega
  não é julgada

## MODIFIED Requirements

### Requirement: A bancada julga pelos dois vereditos, com o motivo

A bancada SHALL oferecer ao Mestre autor os **dois vereditos** em controles distintos —
**cumpriu** e **publicável** — o campo do **motivo** e, no cumpriu, o **desfecho** da atividade —
realizada, com mérito ou mérito extra por auxílio aos colegas —, e SHALL enviá-los **num ato só**
por Guerreiro(a) ou, no prático em equipe, por equipe. A tela SHALL dizer, em linguagem do Mestre, o que cada veredito faz: que
**cumpriu** abre a missão seguinte e lança o resultado da atividade, com o ponto do desfecho, e
que **publicável** é o que leva
aquela entrega à vitrine pública — e apenas isso.

O controle de **publicável** SHALL ficar indisponível quando a declaração não admite o veredito
— quando o Mestre marcou que **não cumpriu**, e na **entrega presencial**, que não tem
comprovação a publicar —, em vez de ser recusado depois do toque. O **motivo** SHALL ser exigido
na própria tela quando o julgamento nega algo: o controle de julgar SHALL ficar indisponível
enquanto o motivo estiver vazio num julgamento de **não cumpriu** ou de **cumpriu e não
publicável**. A tela SHALL dizer que o motivo é lido **pelo Guerreiro(a)**, e por isso se
escreve em linguagem simples.

A tela SHALL dizer que **não passar não elimina** o Guerreiro(a) e que ele pode entregar de
novo. A recusa do núcleo SHALL chegar ao Mestre **com o motivo**, sem apagar o que ele escreveu
nem o veredito que marcou. Julgada, a pendência SHALL **sair da lista**. (`RF-09-133`,
`RF-09-134`, `RN-09-52`, `RN-09-53`, `RF-09-117`, `RN-09-68`)

#### Scenario: Os dois vereditos e o motivo vão num ato só

- **WHEN** o Mestre autor marca cumpriu e publicável e julga
- **THEN** o núcleo recebe os dois vereditos e o motivo numa única operação, e a pendência sai
  da lista

#### Scenario: A tela diz o que cada veredito faz

- **WHEN** o Mestre autor abre uma pendência da bancada
- **THEN** a tela diz que cumpriu abre a missão seguinte e lança o resultado da atividade, e que
  publicável leva a entrega à vitrine

#### Scenario: Cumpriu pede o desfecho

- **WHEN** o Mestre autor marca cumpriu sem escolher o desfecho
- **THEN** o controle de julgar fica indisponível até ele escolher realizada, com mérito ou
  mérito extra por auxílio

#### Scenario: Publicável fica indisponível no que não cumpriu

- **WHEN** o Mestre autor marca que o Guerreiro(a) não cumpriu
- **THEN** o controle de publicável fica indisponível, sem precisar do toque para ser recusado

#### Scenario: Publicável fica indisponível na entrega presencial

- **WHEN** a pendência é uma declaração de entrega no encontro
- **THEN** o controle de publicável fica indisponível, e a tela diz que não há comprovação a
  publicar

#### Scenario: O motivo é exigido antes do toque

- **WHEN** o Mestre autor marca que não cumpriu e deixa o motivo vazio
- **THEN** o controle de julgar fica indisponível até ele escrever o motivo

#### Scenario: Cumpriu e publicável dispensa o motivo na tela

- **WHEN** o Mestre autor marca cumpriu e publicável, sem escrever motivo
- **THEN** o controle de julgar fica disponível

#### Scenario: A tela diz que não passar não elimina

- **WHEN** o Mestre autor abre a bancada
- **THEN** a tela diz que não passar não elimina o Guerreiro(a) e que ele pode entregar de novo

#### Scenario: A recusa do núcleo chega com o motivo e sem limpar a tela

- **WHEN** o núcleo recusa o julgamento
- **THEN** a tela apresenta o motivo da recusa, e o veredito marcado e o texto escrito
  permanecem como estavam

### Requirement: O lançamento pede o julgamento do prático quando ele é exigido

Escolhidos a atividade e o nick, a App 09 SHALL consultar a situação do prático e, quando a
atividade é a **marcada como prático** e o julgamento é **exigido**, apresentar o critério de aceite, a forma aceita, a entrega
do Guerreiro(a) se houver, e os campos **cumpriu**, **publicável** e **motivo**. Sem prático
pendente, e em qualquer outra atividade da missão, os campos NEVER SHALL aparecer.
(`RF-09-150`, `RN-09-65`, `RN-09-66`, `RF-09-133`,
`RF-09-134`)

#### Scenario: Prático pendente abre o julgamento no formulário

- **WHEN** o Mestre escolhe a atividade marcada como prático, que o Guerreiro(a) ainda não
  cumpriu
- **THEN** a aplicação mostra o critério de aceite, a forma aceita, a entrega do Guerreiro(a)
  quando houver, e os campos do julgamento

#### Scenario: Sem declaração, a tela avisa que o comprovante vira a comprovação

- **WHEN** o julgamento é exigido e o Guerreiro(a) não declarou o prático
- **THEN** a aplicação diz que o comprovante do lançamento será a comprovação do prático e que
  ele precisa estar na forma aceita

#### Scenario: Prático cumprido não mostra julgamento

- **WHEN** o Mestre escolhe outra atividade da missão que tem prático, ou a marcada cujo prático
  aquele Guerreiro(a) já cumpriu
- **THEN** a aplicação não mostra os campos do julgamento
