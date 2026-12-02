# Spec Delta

## ADDED Requirements

### Requirement: A App 09 lista as séries de cada desafio de coleta da trilha

A App 09 SHALL apresentar, em cada desafio de coleta da trilha do Mestre autor, as séries
abertas nele, com o nick do Guerreiro(a), o local, o estado e se a série já tem sensor com
credencial ativa. Desafio sem série SHALL ser apresentado como tal, sem erro. (`RF-09-154`)

#### Scenario: O Mestre vê as séries do desafio

- **WHEN** o Mestre abre as séries de um desafio de coleta da sua trilha
- **THEN** a aplicação lista cada série com o nick do Guerreiro(a), o local e o estado

#### Scenario: Desafio ainda sem série

- **WHEN** nenhum Guerreiro(a) abriu série no desafio
- **THEN** a aplicação diz que ainda não há série aberta, sem erro

### Requirement: O Mestre autor emite a credencial do sensor na série do Guerreiro(a)

A App 09 SHALL oferecer, em cada série sem credencial ativa, a emissão da credencial do sensor
de temperatura, pedindo o identificador do aparelho, já sugerido como "sensor-01" e editável. A
série que já tem credencial ativa NEVER SHALL oferecer nova emissão, e a recusa do núcleo SHALL
aparecer na linguagem dele. (`RF-09-152`, `RN-01-53`)

#### Scenario: Emissão na série sem sensor

- **WHEN** o Mestre autor confirma a emissão numa série sem credencial ativa, com o identificador
  do aparelho
- **THEN** o núcleo emite a credencial presa àquela série e à trilha, e a aplicação passa a
  entrega do arquivo

#### Scenario: Série com sensor ativo não oferece emissão

- **WHEN** a série já tem credencial de dispositivo ativa
- **THEN** a aplicação a mostra com sensor ativo e não oferece emitir outra

#### Scenario: Identificador vazio não é enviado

- **WHEN** o Mestre apaga o identificador sugerido e tenta emitir
- **THEN** a aplicação não envia a emissão e pede o identificador do aparelho

### Requirement: A emissão entrega o config.h do sensor preenchido, faltando só o Wi-Fi

A emissão SHALL entregar o arquivo `config.h` do sensor, no formato do firmware, com o endereço
do núcleo, a chave do sensor, a credencial no formato `identificador.segredo`, a série, a unidade
do tipo de coleta do desafio e o certificado raiz da cadeia HTTPS do núcleo, deixando em branco
só o nome e a senha da rede Wi-Fi. (`RF-09-153`)

#### Scenario: O arquivo sai preenchido

- **WHEN** a credencial é emitida
- **THEN** o `config.h` traz o endereço do núcleo, a chave do sensor, a credencial, a série, a
  unidade e o certificado raiz, e os campos de Wi-Fi vêm em branco para o Guerreiro(a)

### Requirement: O segredo da credencial só existe no arquivo entregue

O segredo da credencial de dispositivo SHALL aparecer uma única vez, dentro do `config.h`
entregue. A aplicação NEVER SHALL exibi-lo na tela, NEVER SHALL guardá-lo em armazenamento do
navegador e, fechada a entrega, NEVER SHALL oferecer o arquivo de novo; perdido o arquivo, o
caminho é revogar e emitir outra credencial. (`RN-09-67`, `RN-01-35`)

#### Scenario: O segredo não aparece na tela

- **WHEN** a credencial é emitida e a entrega do arquivo está aberta
- **THEN** nenhum texto da tela contém o segredo

#### Scenario: Fechada a entrega, o arquivo não volta

- **WHEN** o Mestre fecha a entrega do arquivo
- **THEN** a série passa a aparecer com sensor ativo, sem oferecer o arquivo de novo
