# Spec Delta

## ADDED Requirements

### Requirement: O percurso e o progresso ignoram a missão excluída

O percurso do Guerreiro(a), a contagem de missões obrigatórias do progresso e da conclusão da
trilha, as retomadas em aberto e o contexto do assistente SHALL considerar só as missões
**vigentes**. A missão carimbada NEVER SHALL ser próxima missão, nem bloquear a seguinte, nem
contar como obrigatória a cumprir. (`RN-09-58`)

#### Scenario: A missão excluída não bloqueia a seguinte

- **WHEN** o Mestre autor exclui a missão que o Guerreiro(a) ainda não tinha desbloqueado, e
  ele lê o percurso
- **THEN** a próxima missão é a vigente seguinte, e a excluída não aparece no percurso

#### Scenario: A obrigatória excluída deixa de contar no progresso

- **WHEN** o Mestre autor exclui uma missão obrigatória que o Guerreiro(a) não cumpriu
- **THEN** o progresso da trilha conta só as obrigatórias vigentes

#### Scenario: O desbloqueio já cumprido segue gravado

- **WHEN** o Mestre autor exclui uma missão que o Guerreiro(a) já desbloqueou
- **THEN** o desbloqueio e os pontos dele permanecem gravados

### Requirement: Nenhuma tentativa nova recai sobre missão excluída

A submissão do desafio de desbloqueio, o envio e a substituição da comprovação do prático e a
entrega de produção sobre missão carimbada SHALL responder **422**, sem gravar nada.
(`RN-09-58`)

#### Scenario: Submissão do quiz em missão excluída é recusada

- **WHEN** o Guerreiro(a) submete o quiz de desbloqueio de uma missão excluída
- **THEN** o núcleo responde **422** e nenhuma submissão é gravada

#### Scenario: Produção em missão excluída é recusada

- **WHEN** o Guerreiro(a) entrega produção numa missão excluída
- **THEN** o núcleo responde **422** e nada é gravado

### Requirement: O prático pendente da missão excluída segue julgável

A comprovação do prático que aguardava julgamento quando a missão foi excluída SHALL seguir na
fila de entregas do Mestre autor e SHALL ser julgada como antes, com os mesmos efeitos de
pontos e de recompensa. Recompensa de marco a entregar e desafio extra da missão carimbada
SHALL seguir visíveis ao Mestre. (`RN-09-60`)

#### Scenario: A entrega pendente segue na fila

- **WHEN** o Mestre autor exclui uma missão com comprovação de prático aguardando julgamento
- **THEN** a comprovação segue na fila de entregas a julgar do Mestre

#### Scenario: O julgamento que cumpriu credita os pontos

- **WHEN** o Mestre autor julga como cumprido o prático pendente de uma missão excluída
- **THEN** o núcleo grava o veredito e credita os 5 pontos, como em missão vigente
