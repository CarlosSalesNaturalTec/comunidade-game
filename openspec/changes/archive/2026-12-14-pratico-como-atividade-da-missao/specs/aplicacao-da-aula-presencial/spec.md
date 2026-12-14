## ADDED Requirements

### Requirement: O prático em equipe se entrega no caminho das equipes

No caminho das equipes, a App 01 SHALL oferecer ao aparelho da equipe da aula a **entrega da
comprovação do prático em equipe**, com o critério de aceite, a forma aceita e o aviso da mídia
guardada, como na tela do desbloqueio, e SHALL dizer que a entrega vale pela equipe e que o
Mestre a julga uma vez. Na tela do desbloqueio do percurso, o prático em equipe NEVER SHALL
receber entrega individual: a tela SHALL dizer que a entrega é da equipe, no caminho das equipes.
(`RF-04-85`, `RN-04-43`, `RF-04-76`)

#### Scenario: A equipe entrega o prático pelo aparelho dela

- **WHEN** a equipe da aula abre, no caminho das equipes, a missão cujo prático é em equipe
- **THEN** a tela apresenta o critério, a forma aceita e o aviso, e recebe a comprovação uma vez,
  pela equipe

#### Scenario: O percurso individual encaminha à equipe

- **WHEN** o Guerreiro(a) abre, no próprio percurso, o desbloqueio de prático em equipe
- **THEN** a tela diz que a entrega é da equipe, no caminho das equipes, e não oferece envio
