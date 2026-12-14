## ADDED Requirements

### Requirement: O envio em partes termina quando o armazenamento confirma o arquivo

A camada de acesso SHALL enviar o arquivo pela sessão retomável parte a parte, avançando pela
posição que o armazenamento confirma, e SHALL **encerrar o envio** assim que o armazenamento
confirmar o arquivo inteiro: depois da confirmação, NEVER SHALL enviar nenhuma outra parte. A
consulta de retomada a uma sessão já concluída SHALL apontar o arquivo como inteiro, e NEVER
SHALL mandar reenviar desde o início. O progresso apresentado NEVER SHALL recuar depois de a
parte ser confirmada. Vale para todo envio de mídia das aplicações — conteúdo e comprovante na
App 09, criação original e comprovação do prático na App 05. (`RF-09-19`, `RF-09-149`,
`RF-05-40`, `RF-05-91`)

#### Scenario: Arquivo de várias partes termina na confirmação

- **WHEN** o Mestre envia como comprovante um vídeo de 30 MB, maior que uma parte
- **THEN** a camada envia cada parte uma única vez, encerra quando o armazenamento confirma o
  arquivo, e o lançamento segue

#### Scenario: Arquivo de uma parte só termina na confirmação

- **WHEN** o arquivo cabe numa única parte e o armazenamento o confirma
- **THEN** a camada encerra o envio sem nova parte

#### Scenario: Retomada de sessão já concluída não reenvia nada

- **WHEN** a aplicação consulta de onde retomar uma sessão que já recebeu o arquivo inteiro
- **THEN** a camada aponta o arquivo como inteiro, e nenhum byte é reenviado

#### Scenario: Retomada no meio continua da posição confirmada

- **WHEN** a sessão confirmou parte do arquivo e a aplicação retoma o envio
- **THEN** a camada envia a partir da posição confirmada até a confirmação do arquivo inteiro
