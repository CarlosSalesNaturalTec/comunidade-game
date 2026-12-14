## ADDED Requirements

### Requirement: O lançamento da atividade marcada como prático traz o julgamento

Quando a atividade lançada é a **marcada como prático** da missão e o Guerreiro(a) ainda **não
o cumpriu**, o lançamento dele **pelo ato por atividade** SHALL trazer o **julgamento** — cumpriu, publicável e motivo —, sob pena de
**422**. Julgamento onde não há o que julgar — atividade sem a marca, quiz, avulsa ou prático
cumprido — SHALL ser recusado com **422**, e as demais atividades da missão se lançam sem ele. Resultado e julgamento SHALL ser gravados **na mesma
transação**. O desfecho do lançamento é o do Resultado do prático, e o ponto é o da tabela da atividade; o
julgamento NEVER SHALL creditar à parte. (`RF-09-150`, `RN-09-65`, `RF-09-133`, `RN-09-68`)

#### Scenario: Lançamento sem o julgamento exigido é recusado

- **WHEN** o Mestre autor lança a atividade marcada como prático, que o Guerreiro(a) não
  cumpriu, sem o julgamento
- **THEN** o núcleo responde **422** nomeando o julgamento como o que falta, e nada é gravado

#### Scenario: Julgamento onde não há prático a julgar é recusado

- **WHEN** o lançamento traz julgamento numa atividade sem a marca de prático, inclusive outra
  atividade da missão que tem prático, ou numa cujo prático o Guerreiro(a) já cumpriu
- **THEN** o núcleo responde **422** e nada é gravado

#### Scenario: Sem prático pendente, o lançamento segue sem julgamento

- **WHEN** o Mestre autor lança uma atividade que não é a marcada como prático, ou cujo prático
  o Guerreiro(a) já cumpriu
- **THEN** o núcleo grava o Resultado sem pedir julgamento

#### Scenario: Julgamento recusado não grava o Resultado

- **WHEN** o lançamento traz julgamento negativo sem motivo
- **THEN** o núcleo responde **422** pelo motivo, e nem o Resultado nem o julgamento são gravados

#### Scenario: Cumpriu credita só o Resultado

- **WHEN** o lançamento traz o julgamento de que o Guerreiro(a) cumpriu, com desfecho de mérito
  extra por auxílio numa atividade individual
- **THEN** o núcleo grava o Resultado com os 20 pontos regulares e os 10 extras da tabela, nenhum
  crédito do prático à parte, e a missão seguinte se abre

## REMOVED Requirements

### Requirement: O lançamento traz o julgamento do prático da missão quando ele não foi cumprido

**Reason**: Decisão do fundador de 2026-12-14 — o julgamento acompanha só a atividade marcada como
prático, e o cumpriu não credita mais os 5 pontos à parte (`RN-09-65`, `RN-09-68`).

**Migration**: Substituído por "O lançamento da atividade marcada como prático traz o julgamento".
