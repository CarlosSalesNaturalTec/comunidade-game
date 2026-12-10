# Spec Delta

## ADDED Requirements

### Requirement: Série de desafio de missão excluída não recebe registro

O registro de coleta numa série cujo desafio pertence a missão carimbada SHALL responder
**422**, sem gravar nada nem creditar ponto, venha do Guerreiro(a) ou de sensor por credencial
de dispositivo. Os registros anteriores à exclusão SHALL permanecer intactos. (`RN-09-58`;
aplicação confirmada pelo fundador em 2026-12-10)

#### Scenario: Registro manual é recusado

- **WHEN** o Guerreiro(a) grava medição em série aberta de desafio de missão excluída
- **THEN** o núcleo responde **422**, nada é gravado e nenhum ponto é creditado

#### Scenario: Registro de sensor é recusado

- **WHEN** um sensor envia medição, por credencial de dispositivo, a série de desafio de missão
  excluída
- **THEN** o núcleo responde **422** e nada é gravado

#### Scenario: Os registros anteriores ficam

- **WHEN** o Mestre autor exclui a missão de um desafio com registros gravados
- **THEN** os registros seguem no histórico da série do Guerreiro(a)
