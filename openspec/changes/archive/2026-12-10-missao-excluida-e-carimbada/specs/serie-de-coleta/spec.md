# Spec Delta

## ADDED Requirements

### Requirement: Desafio de coleta de missão excluída não abre série

O desafio de coleta cuja missão foi carimbada NEVER SHALL aparecer entre os desafios
disponíveis ao Guerreiro(a), e a abertura de série sobre ele SHALL responder **422**. As séries
e registros já gravados SHALL seguir guardados e nas leituras públicas do território.
(`RN-09-58`; aplicação confirmada pelo fundador em 2026-12-10)

#### Scenario: O desafio some dos disponíveis

- **WHEN** o Mestre autor exclui a missão de um desafio de coleta e o Guerreiro(a) consulta os
  desafios disponíveis
- **THEN** o desafio não aparece

#### Scenario: Série nova é recusada

- **WHEN** o Guerreiro(a) abre série sobre desafio de coleta de missão excluída
- **THEN** o núcleo responde **422** e nenhuma série é criada

#### Scenario: O dado já coletado segue público

- **WHEN** o Mestre autor exclui a missão de um desafio cujas séries têm registros publicáveis
- **THEN** esses registros seguem nas leituras públicas do território como antes
