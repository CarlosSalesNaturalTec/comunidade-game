# Spec Delta

## ADDED Requirements

### Requirement: As atividades da missão excluída são carimbadas junto

Na exclusão da missão, cada atividade **vigente** dela SHALL ser carimbada no mesmo ato, com o
tratamento da remoção da atividade: a escolha corrente das equipes que a apontavam SHALL ser
zerada, e os fatos que a apontam SHALL ficar intactos. A exclusão SHALL ser **recusada com
422**, sem alterar nada, enquanto houver **partida de quiz aberta** sobre alguma atividade da
missão. (`RN-09-58`, `RN-09-47`, `RF-09-138`)

#### Scenario: As atividades saem com a missão

- **WHEN** o Mestre autor exclui uma missão com duas atividades, uma delas com Resultado
  lançado
- **THEN** as duas atividades ficam carimbadas e o Resultado permanece como estava

#### Scenario: A escolha corrente da equipe é zerada

- **WHEN** o Mestre autor exclui uma missão cuja atividade uma equipe declarou estar
  trabalhando
- **THEN** a equipe passa a não declarar atividade corrente alguma

#### Scenario: Partida de quiz aberta impede a exclusão

- **WHEN** o Mestre autor exclui uma missão sobre cuja atividade corre uma partida de quiz
  aberta
- **THEN** o núcleo responde **422** dizendo que a partida precisa ser encerrada antes, e nem a
  missão nem as atividades são carimbadas

#### Scenario: Fato novo sobre atividade da missão excluída é recusado

- **WHEN** o Mestre lança Resultado numa atividade de missão excluída
- **THEN** o núcleo responde **422**, como para qualquer atividade carimbada
