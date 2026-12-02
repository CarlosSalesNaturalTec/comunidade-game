# Spec Delta

## ADDED Requirements

### Requirement: O Mestre autor lista as séries abertas no seu desafio de coleta

O núcleo SHALL devolver, ao Mestre autor do desafio de coleta e ao Admin, as séries abertas
naquele desafio, paginadas pelo contrato de listagem, cada uma com o nick do Guerreiro(a)
coletor, o rótulo do local, o estado, a data de abertura e se há credencial de dispositivo
ativa presa a ela. Outro Mestre e os demais papéis SHALL receber 403. (`RF-09-154`,
`RN-01-53`)

#### Scenario: O Mestre autor vê as séries do seu desafio

- **WHEN** o Mestre autor consulta as séries de um desafio de coleta da sua trilha
- **THEN** o núcleo devolve cada série aberta nele, com o nick do Guerreiro(a), o local, o estado
  e a data de abertura

#### Scenario: A série com sensor ativo aparece marcada

- **WHEN** uma das séries do desafio já tem credencial de dispositivo ativa
- **THEN** a série vem marcada como tendo credencial ativa, e as demais como não tendo

#### Scenario: Outro Mestre não lista as séries

- **WHEN** um Mestre que não é autor do desafio, ou um Guerreiro(a), consulta as séries dele
- **THEN** o núcleo responde 403 e não devolve série alguma

#### Scenario: Desafio inexistente

- **WHEN** a consulta aponta um desafio de coleta que não existe
- **THEN** o núcleo responde 404
