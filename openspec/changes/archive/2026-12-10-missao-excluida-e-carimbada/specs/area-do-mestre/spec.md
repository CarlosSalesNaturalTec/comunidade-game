# Spec Delta

## ADDED Requirements

### Requirement: A linha da missão exclui a missão, depois de confirmar

Em "Minhas trilhas", a linha de cada missão SHALL oferecer **Excluir** ao Mestre autor, em
qualquer situação da trilha. A tela SHALL pedir confirmação em linha antes de excluir, dizendo
que a missão e o que pertence a ela saem da trilha e que o já feito pelos Guerreiros(as) fica
guardado. Excluída, a missão SHALL sair da lista e as seguintes SHALL aparecer nas posições
novas que o núcleo devolveu. (`RF-09-138`, `RN-09-58`)

#### Scenario: A exclusão pede confirmação

- **WHEN** o Mestre autor pede a exclusão de uma missão
- **THEN** a tela pede confirmação antes de chamar o núcleo, e cancelar não altera nada

#### Scenario: A missão excluída sai da lista e as seguintes sobem

- **WHEN** o Mestre autor confirma a exclusão da segunda missão de quatro
- **THEN** a missão sai da lista, e a terceira e a quarta aparecem como segunda e terceira

#### Scenario: Recusa por partida aberta em linguagem simples

- **WHEN** o núcleo recusa a exclusão porque corre partida de quiz aberta sobre uma atividade
  da missão
- **THEN** a tela diz que a partida precisa ser encerrada antes, e a missão permanece na lista

### Requirement: A confirmação avisa quando a exclusão tira a trilha do ar

Quando a trilha está **publicada** e a missão a excluir é a sondagem ou a única com desafio de
coleta, a confirmação SHALL dizer que a trilha **sai do ar** e qual trava fica faltando. Depois
da exclusão, a tela SHALL apresentar a situação e o motivo devolvidos pelo núcleo.
(`RF-09-139`, `RN-09-59`)

#### Scenario: Excluir a sondagem de trilha publicada avisa antes

- **WHEN** o Mestre autor pede a exclusão da sondagem de uma trilha publicada
- **THEN** a confirmação diz que a trilha sai do ar e que fica faltando a missão de sondagem

#### Scenario: Missão comum não traz o aviso

- **WHEN** o Mestre autor pede a exclusão de uma missão comum sem o único desafio de coleta
- **THEN** a confirmação não fala em tirar a trilha do ar

#### Scenario: A situação despublicada aparece depois da exclusão

- **WHEN** o Mestre autor confirma a exclusão que despublica a trilha
- **THEN** a tela mostra a trilha despublicada com o motivo gerado pelo núcleo
