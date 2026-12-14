# area-do-mestre Specification

## Purpose

A App 09 é a casa do Mestre: é nela que ele escreve a trilha que a plataforma inteira consome,
e é dela que saem a missão, a atividade e a cadência de retomada. Esta capacidade cobre como o
Mestre entra na aplicação, o que a sessão e o papel lhe abrem, e a autoria de trilha, missão e
atividade de ponta a ponta.

## Requirements

### Requirement: A Área do Mestre é inteiramente autenticada e se identifica por chave

A App 09 SHALL apresentar a chave de aplicação dela em toda chamada ao núcleo e NEVER SHALL
expor tela de autoria a quem não tem sessão aberta. Visitante não alcança tela alguma.
(`RF-01-02`, `RN-01-32`, PRD-09 §4)

#### Scenario: Quem não tem sessão vê a entrada

- **WHEN** alguém abre qualquer endereço da aplicação sem sessão aberta
- **THEN** a aplicação apresenta a tela de entrada, e nenhuma trilha aparece

#### Scenario: A chave acompanha toda chamada

- **WHEN** a aplicação chama qualquer rota de dados do núcleo
- **THEN** a chamada leva a chave de aplicação da App 09 do ambiente em que ela roda

### Requirement: O Mestre entra por login social, e o papel vem do núcleo

A App 09 SHALL abrir sessão para o adulto que autentica pela conta social e SHALL guardar o
papel que o núcleo devolveu, que é o que governa o que ele alcança dali em diante. Conta social
sem cadastro correspondente SHALL ler a recusa com a orientação de solicitar participação pela
vitrine, sem que sessão alguma se abra. (`RF-01-09`, `RF-01-10`, `RN-01-04`, PRD-09 §4)

#### Scenario: Mestre com cadastro entra

- **WHEN** um Mestre autentica pela conta social associada ao cadastro dele
- **THEN** a aplicação abre a sessão e apresenta as telas de autoria

#### Scenario: O papel vem do núcleo, não da tela

- **WHEN** a sessão é aberta
- **THEN** o papel que governa a aplicação é o que o núcleo devolveu, e nenhuma escolha na tela
  o altera

#### Scenario: Conta social sem cadastro lê a orientação

- **WHEN** um adulto autentica com conta social que não corresponde a persona cadastrada
- **THEN** a aplicação apresenta a recusa com a orientação de solicitar participação pela
  vitrine, e nenhuma sessão é aberta

#### Scenario: Sessão expirada devolve à entrada

- **WHEN** o Mestre aciona uma tela de autoria e o núcleo recusa a sessão por expirada
- **THEN** a aplicação o devolve à tela de entrada, informando que a sessão terminou

### Requirement: O Guerreiro(a) não entra na Área do Mestre

A App 09 NEVER SHALL abrir sessão para persona de Guerreiro(a): a aplicação é de adulto, e o
Guerreiro(a) não a acessa. A recusa SHALL ser apresentada em linguagem simples, sem código de
erro cru. (PRD-09 §4)

#### Scenario: Guerreiro(a) é recusado na entrada

- **WHEN** uma credencial de Guerreiro(a) é apresentada à entrada da App 09
- **THEN** a aplicação recusa em linguagem simples e nenhuma sessão é aberta

### Requirement: O Mestre cria a trilha vinculada a um poder do catálogo

A App 09 SHALL permitir ao Mestre criar trilha informando nome, objetivo, área do conhecimento
e um **poder do catálogo**, e a trilha criada SHALL nascer em **rascunho**. O seletor SHALL
oferecer apenas poder **ativo** e de **natureza de Guerreiro(a)**; a recusa do núcleo a poder
fora dessa natureza SHALL ser apresentada em linguagem simples. (`RF-09-01`, `RN-01-43`)

#### Scenario: Mestre cria a trilha

- **WHEN** um Mestre em sessão informa nome, objetivo, área do conhecimento e um poder do
  catálogo e confirma
- **THEN** a trilha passa a existir em rascunho, com ele como autor, e a aplicação a apresenta
  entre as dele

#### Scenario: Campo obrigatório em falta

- **WHEN** o Mestre confirma a criação com nome, objetivo, área do conhecimento ou poder vazios
- **THEN** a aplicação aponta o campo em falta e nenhuma trilha passa a existir

#### Scenario: O seletor não oferece poder sem trilha

- **WHEN** o Mestre abre o seletor de poder
- **THEN** o Poder Sustentador e qualquer poder que não seja de Guerreiro(a) não lhe são
  oferecidos

### Requirement: A aplicação apresenta ao Mestre as trilhas dele, com a situação de cada uma

A App 09 SHALL apresentar ao Mestre em sessão as trilhas de que ele é autor, com nome, poder,
área do conhecimento e **situação** — rascunho, publicada ou despublicada —, e NEVER SHALL
apresentar-lhe o rascunho de outro Mestre. Na trilha despublicada, a aplicação SHALL apresentar
o **motivo** registrado — pelo Admin, ou pelo núcleo quando a correção do próprio Mestre a
despublicou —, para que o autor saiba o que corrigir, e NEVER SHALL atribuir ao Admin o motivo
que ele não registrou. (`RF-09-04`, `RF-09-10`, `RN-09-59`)

#### Scenario: O Mestre lê os próprios rascunhos

- **WHEN** um Mestre em sessão abre a lista das trilhas dele
- **THEN** a aplicação apresenta as trilhas de que ele é autor, rascunhos inclusive, com a
  situação de cada uma

#### Scenario: Rascunho alheio não aparece

- **WHEN** um Mestre em sessão abre a lista das trilhas dele e outro Mestre tem trilha em
  rascunho
- **THEN** a trilha do outro Mestre não aparece na lista

#### Scenario: O motivo da despublicação aparece ao autor

- **WHEN** um Mestre em sessão abre a lista e uma trilha dele está despublicada
- **THEN** a aplicação apresenta a situação despublicada e o motivo registrado

#### Scenario: O motivo gerado pela correção não é atribuído ao Admin

- **WHEN** uma trilha do Mestre foi despublicada pela correção que ele próprio fez
- **THEN** a aplicação apresenta o motivo sem dizer que foi registrado pelo Admin

### Requirement: O Mestre acrescenta missões à trilha, ordenadas e declaradas

A App 09 SHALL permitir ao Mestre autor acrescentar missão à trilha informando **título**,
**posição** na sequência, **nível de dificuldade**, a declaração de **obrigatória ou opcional**
e a **etapa do ciclo** a que ela pertence. A aplicação SHALL apresentar as missões **paginadas
pelas quatro etapas do ciclo** — abertura, desenvolvimento, marcos e fechamento —, e dentro de
cada etapa na ordem da posição. Etapa sem missão SHALL permanecer visível, declarando que
ainda não tem missão. (`RF-09-02`, `RF-09-03`, `RF-09-80`)

#### Scenario: Mestre acrescenta missão

- **WHEN** o Mestre autor informa título, posição, dificuldade, obrigatoriedade e etapa do
  ciclo e confirma
- **THEN** a missão passa a existir naquela posição da trilha e a aplicação a apresenta na
  etapa que ele declarou

#### Scenario: As missões aparecem separadas pela etapa do ciclo

- **WHEN** o Mestre autor abre trilha cujas missões estão em etapas diferentes
- **THEN** a aplicação apresenta uma etapa por vez, e cada missão aparece apenas na etapa que
  ela declara

#### Scenario: Dentro da etapa vale a ordem da posição

- **WHEN** o Mestre autor abre uma etapa com mais de uma missão
- **THEN** a aplicação as apresenta na ordem crescente da posição

#### Scenario: Etapa sem missão continua visível

- **WHEN** o Mestre autor abre trilha em que nenhuma missão declara a etapa de fechamento
- **THEN** a aplicação apresenta a etapa de fechamento assim mesmo, declarando que ela ainda
  não tem missão

#### Scenario: A nova missão nasce na etapa que o Mestre está lendo

- **WHEN** o Mestre autor abre a etapa de marcos e pede uma nova missão
- **THEN** o formulário já traz marcos como etapa declarada, e o Mestre pode alterá-la antes
  de confirmar

#### Scenario: Declaração de obrigatoriedade em falta

- **WHEN** o Mestre confirma a missão sem declarar se ela é obrigatória ou opcional
- **THEN** a aplicação aponta a declaração em falta e nenhuma missão passa a existir

#### Scenario: Missão de trilha alheia é recusada

- **WHEN** um Mestre que não é o autor tenta acrescentar missão à trilha
- **THEN** a aplicação apresenta a recusa do núcleo e a trilha permanece como estava

### Requirement: O Mestre declara a missão de sondagem que abre a trilha

A App 09 SHALL permitir ao Mestre autor marcar como **sondagem** a missão que ocupa a primeira
posição da trilha, e SHALL apresentar em linguagem simples a recusa do núcleo à sondagem fora
da primeira posição e à segunda sondagem na mesma trilha. A aplicação SHALL aceitar trilha em
rascunho **sem** sondagem — a trava é da publicação, que não é desta fatia. (`RF-09-81`)

#### Scenario: Sondagem na primeira posição

- **WHEN** o Mestre autor marca como sondagem a missão da primeira posição
- **THEN** a aplicação grava a marcação e passa a distinguir a sondagem das demais missões

#### Scenario: Segunda sondagem é recusada em linguagem simples

- **WHEN** o Mestre autor tenta marcar uma segunda missão da trilha como sondagem
- **THEN** a aplicação apresenta que a trilha já tem sondagem, sem código de erro cru, e a
  sondagem existente permanece

#### Scenario: Rascunho sem sondagem é aceito

- **WHEN** o Mestre cria a trilha e ainda não declarou a sondagem
- **THEN** a aplicação a mantém em rascunho sem cobrar a sondagem

### Requirement: O Mestre cria as atividades da missão

A App 09 SHALL permitir ao Mestre autor criar atividade dentro de uma missão informando
**título**, **descrição**, **modalidade**, **formato**, **natureza** e **produção esperada**, e
SHALL apontar o campo em falta sem gravar quando o núcleo recusar atividade sem modalidade ou sem
formato. A aplicação SHALL apresentar as atividades já criadas **nomeando modalidade e formato em
português** — nunca o valor cru do enum — e SHALL permitir **corrigir** e **remover** cada uma,
em qualquer situação da trilha. (`RF-09-69`, `RF-09-70`, `RF-09-127`, `RF-09-128`)

#### Scenario: Mestre cria atividade

- **WHEN** o Mestre autor informa título, descrição, modalidade, formato, natureza e produção
  esperada e confirma
- **THEN** a atividade passa a existir naquela missão e a aplicação a apresenta entre as dela

#### Scenario: Atividade sem modalidade é recusada

- **WHEN** o Mestre confirma a atividade sem declarar a modalidade
- **THEN** a aplicação aponta o campo em falta e nenhuma atividade passa a existir

#### Scenario: A natureza aceita valor novo

- **WHEN** o Mestre informa natureza que não está entre as do Ciclo 01
- **THEN** a aplicação a aceita, porque a natureza é lista aberta

#### Scenario: A linha da atividade nomeia modalidade e formato em português

- **WHEN** o Mestre autor abre o bloco Atividades de uma missão com atividade em equipe com
  familiar e on-line assíncrona
- **THEN** a linha a apresenta como "Em equipe com familiar" e "On-line assíncrona", e não como
  `em_equipe_com_familiar / on_line_assincrona`

### Requirement: A autoria não exige do Mestre conhecimento técnico

A App 09 NEVER SHALL exigir do Mestre escrever código, HTML ou configuração técnica em campo
algum da autoria, e SHALL apresentar toda recusa do núcleo em linguagem simples, sem jargão de
TI e sem código de erro cru. (`RF-09-12`, PRD-09 §10)

#### Scenario: Nenhum campo pede código

- **WHEN** o Mestre percorre a criação de trilha, missão e atividade
- **THEN** nenhum campo lhe pede código, marcação ou configuração técnica

#### Scenario: A recusa do núcleo é traduzida

- **WHEN** o núcleo recusa uma escrita da autoria
- **THEN** a aplicação apresenta o que falta em linguagem simples, sem expor o código do erro

### Requirement: O Mestre declara a culminância da trilha

A App 09 SHALL oferecer ao Mestre autor, dentro da trilha, a declaração da **culminância** —
descrição da criação original esperada, modalidade individual ou em equipe, e critério de
validação. A aplicação SHALL apresentar a culminância já declarada e permitir substituí-la, e
NEVER SHALL oferecer a declaração em trilha de outro Mestre.

A culminância apresentada SHALL ser a **gravada no núcleo**, não apenas a declarada na sessão
corrente: ao reabrir a trilha em sessão nova, a aplicação SHALL apresentar a descrição, a
modalidade e o critério de validação já gravados, e o formulário de substituição SHALL nascer
**preenchido** com eles. A aplicação NEVER SHALL afirmar que a trilha não tem culminância
quando ela existe no núcleo, e NEVER SHALL oferecer a declaração como se fosse a primeira
quando há uma a substituir — declarar de novo substitui a anterior, e um formulário vazio faria
o Mestre perder o critério que já escreveu. (`RF-09-29`, `RF-09-30`)

#### Scenario: Mestre declara a culminância

- **WHEN** o Mestre autor preenche descrição, modalidade e critério e confirma
- **THEN** a aplicação grava a culminância no núcleo e passa a apresentá-la na trilha

#### Scenario: Campo obrigatório em falta

- **WHEN** o Mestre confirma sem o critério de validação
- **THEN** a aplicação apresenta a recusa em linguagem simples e nada é gravado

#### Scenario: A declaração substitui a culminância anterior

- **WHEN** o Mestre autor declara a culminância de uma trilha que já tem uma
- **THEN** a aplicação apresenta os novos valores no lugar dos anteriores

#### Scenario: A culminância reabre em sessão nova

- **WHEN** o Mestre autor declarou a culminância numa sessão anterior e abre a trilha em sessão
  nova, sem declarar nada antes
- **THEN** a aplicação apresenta a culminância gravada, e não a mensagem de que a trilha ainda
  não tem culminância declarada

#### Scenario: O formulário de substituição nasce preenchido

- **WHEN** o Mestre autor abre a alteração da culminância de uma trilha que já tem uma
- **THEN** a descrição, a modalidade e o critério de validação gravados já estão no formulário

### Requirement: O Mestre publica a própria trilha e lê o que falta quando é recusado

A App 09 SHALL oferecer ao Mestre autor a **publicação** da própria trilha, em rascunho ou
despublicada, sem passar por aprovação. Onde oferece a publicação, a aplicação SHALL
apresentar **permanentemente** quais das três travas ainda faltam — a **missão de sondagem**,
o **desafio de coleta de dados reais** e a **culminância** —, sem exigir que o Mestre tente
publicar primeiro, e SHALL acompanhar o que ele acabou de declarar. Esse painel NEVER SHALL
impedir a tentativa de publicar: quem recusa é o núcleo. Recusada a publicação, a aplicação
SHALL apresentar, em linguagem simples e sem jargão, **exatamente o que falta** — a missão de
sondagem, o desafio de coleta, a culminância, ou mais de uma delas —, e NEVER SHALL apresentar
código de erro nem mensagem técnica. (`RF-09-05`, `RF-09-06`, `RF-09-07`, `RF-09-08`,
`RF-09-12`, `RF-09-82`)

#### Scenario: O painel diz o que falta antes de qualquer tentativa

- **WHEN** o Mestre autor abre trilha em rascunho sem sondagem, sem desafio de coleta e sem
  culminância, e não tenta publicar
- **THEN** a aplicação já apresenta as três travas como pendentes

#### Scenario: O painel deixa de apontar a trava que acabou de ser declarada

- **WHEN** o Mestre autor declara a culminância da trilha
- **THEN** o painel deixa de apontar a culminância como pendente, sem que ele recarregue a
  tela

#### Scenario: O painel declara a trilha pronta para publicar

- **WHEN** o Mestre autor abre trilha em rascunho que atende às três travas
- **THEN** o painel declara que não falta nada para publicar

#### Scenario: O painel não impede a tentativa de publicar

- **WHEN** o Mestre autor publica trilha com trava pendente no painel
- **THEN** a aplicação leva o pedido ao núcleo e apresenta a recusa que ele devolve

#### Scenario: Trilha completa é publicada

- **WHEN** o Mestre autor publica trilha que atende às três travas
- **THEN** a aplicação apresenta a trilha como publicada

#### Scenario: A recusa diz em linguagem simples o que falta

- **WHEN** a publicação é recusada por faltar a culminância
- **THEN** a aplicação apresenta que falta a culminância, em linguagem simples

#### Scenario: A recusa lista todas as travas que faltam

- **WHEN** a publicação é recusada por faltarem as três travas
- **THEN** a aplicação apresenta as três, e não apenas uma

#### Scenario: O Mestre republica a trilha corrigida

- **WHEN** o Mestre autor corrige a trilha despublicada e publica de novo
- **THEN** a aplicação apresenta a trilha como publicada e deixa de apresentar o motivo

#### Scenario: A publicação não é oferecida em trilha alheia

- **WHEN** um Mestre abre uma trilha de que não é autor
- **THEN** a aplicação não oferece a ação de publicar

### Requirement: O Mestre etiqueta a trilha com os ODS que ela toca

A App 09 SHALL oferecer ao Mestre autor, dentro da trilha, a declaração das **etiquetas ODS**
da trilha — o **objetivo**, escolhido de 1 a 18, e a **meta** opcional, quando ele souber. A
aplicação SHALL apresentar as etiquetas já declaradas e permitir **acrescentar, alterar e
remover** antes de confirmar, gravando o conjunto resultante de uma vez. A aplicação NEVER
SHALL exigir que o Mestre digite código, sigla técnica ou identificador, e NEVER SHALL oferecer
a declaração em trilha de outro Mestre. (`RF-09-92`, `RF-09-12`)

#### Scenario: Mestre etiqueta a trilha

- **WHEN** o Mestre autor escolhe o objetivo 4, informa a meta "4.7" e confirma
- **THEN** a aplicação grava a etiqueta no núcleo e passa a apresentá-la na trilha

#### Scenario: Mestre etiqueta sem saber a meta

- **WHEN** o Mestre autor escolhe o objetivo 13 e confirma sem informar a meta
- **THEN** a aplicação grava a etiqueta apenas com o objetivo, e nada é recusado

#### Scenario: Mestre declara mais de um objetivo na trilha

- **WHEN** o Mestre autor acrescenta os objetivos 4 e 13 e confirma
- **THEN** a aplicação apresenta os dois objetivos na trilha

#### Scenario: O que o Mestre remove some da trilha

- **WHEN** o Mestre autor remove um dos objetivos declarados e confirma
- **THEN** a aplicação deixa de apresentar aquele objetivo na trilha

#### Scenario: O Mestre retira todas as etiquetas

- **WHEN** o Mestre autor remove todos os objetivos e confirma
- **THEN** a aplicação apresenta a trilha sem etiqueta, e a trilha segue publicável

#### Scenario: A etiquetagem não é oferecida em trilha alheia

- **WHEN** um Mestre abre uma trilha de que não é autor
- **THEN** a aplicação não oferece a ação de etiquetar

### Requirement: O Mestre etiqueta uma missão à parte quando ela toca objetivo diferente

A App 09 SHALL oferecer ao Mestre autor, dentro de cada missão, a declaração das **etiquetas
ODS da missão**, pelo mesmo caminho da trilha e igualmente opcional. A aplicação SHALL deixar
claro que a etiqueta da missão só é necessária quando ela toca objetivo **diferente** do da
trilha, e que a missão sem etiqueta própria responde pela da trilha. A confirmação na missão
NEVER SHALL alterar as etiquetas da trilha. (`RF-09-98`, `RF-09-12`)

#### Scenario: Mestre etiqueta uma missão

- **WHEN** o Mestre autor escolhe o objetivo 13 dentro de uma missão e confirma
- **THEN** a aplicação grava a etiqueta na missão e passa a apresentá-la ali

#### Scenario: Missão sem etiqueta responde pela da trilha

- **WHEN** o Mestre autor abre uma missão sem etiqueta própria numa trilha etiquetada
- **THEN** a aplicação apresenta que a missão responde pela etiqueta da trilha

#### Scenario: Etiquetar a missão não mexe na trilha

- **WHEN** o Mestre autor confirma as etiquetas de uma missão
- **THEN** a aplicação continua apresentando as etiquetas da trilha inalteradas

### Requirement: O Mestre vê a cobertura de ODS da sua trilha

A App 09 SHALL apresentar ao Mestre autor, na trilha, a **cobertura de ODS resultante** do que
ele etiquetou — os objetivos distintos da trilha e das missões dela, reunidos. A cobertura
SHALL ser apresentada como resultado agregado da trilha, e NEVER SHALL ser apresentada por
Guerreiro(a). (`RF-09-94`, `RN-01-24`)

#### Scenario: A cobertura reúne trilha e missões

- **WHEN** o Mestre autor etiquetou a trilha com o objetivo 4 e uma missão com o objetivo 13
- **THEN** a aplicação apresenta a cobertura da trilha com os objetivos 4 e 13

#### Scenario: A cobertura acompanha o que o Mestre acabou de declarar

- **WHEN** o Mestre autor acrescenta um objetivo novo e confirma
- **THEN** a aplicação apresenta a cobertura já com o objetivo novo

#### Scenario: Trilha sem etiqueta apresenta cobertura vazia

- **WHEN** a trilha e as missões dela não têm etiqueta
- **THEN** a aplicação apresenta a cobertura vazia, sem apresentar erro

### Requirement: A aplicação apresenta ao Mestre as suas turmas, separadas por formato

A App 09 SHALL apresentar ao Mestre em sessão a área **Minhas turmas**, com as aulas das
comunidades dele e as atividades **on-line** de que é autor. As atividades **presenciais** NEVER
SHALL ter seção própria na área: elas aparecem dentro da aula, no atalho de lançamento da tela
da aula (decisão do fundador de 2026-11-20). A área NEVER SHALL exibir turma de outra
comunidade nem atividade de outro Mestre.
A aula de situação **cancelada** NEVER SHALL ser listada: não há encontro, presença nem
ocorrência a lançar nela, e o núcleo já não a devolve (decisão do fundador de 2026-11-16 e de
2026-11-20).

Nenhuma tela desta área SHALL exibir imagem real de Guerreiro(a): o Guerreiro(a) aparece por
**nick e avatar** (`RN-09-18`). (`RF-09-42`, `RF-09-73`, `RN-09-08`)

#### Scenario: A área lista as turmas do Mestre em sessão

- **WHEN** o Mestre abre Minhas turmas
- **THEN** a aplicação lista as aulas das comunidades dele e as atividades on-line de que é autor

#### Scenario: As atividades presenciais e on-line aparecem separadas

- **WHEN** o Mestre abre Minhas turmas e é autor de atividades presenciais
- **THEN** a área não apresenta seção de atividades presenciais, e elas seguem oferecidas para
  lançamento na tela da aula

#### Scenario: A área não exibe imagem real de criança

- **WHEN** a aplicação apresenta os Guerreiros e Guerreiras de uma turma
- **THEN** cada um aparece por nick e avatar, e nenhuma imagem real é exibida

#### Scenario: Aula cancelada não aparece na lista

- **WHEN** o Mestre abre Minhas turmas e uma das aulas das comunidades dele está cancelada
- **THEN** a lista de aulas traz as demais e não traz a cancelada

#### Scenario: Só aulas canceladas dão lista vazia

- **WHEN** todas as aulas das comunidades do Mestre estão canceladas
- **THEN** a área apresenta a mesma mensagem de nenhuma aula agendada

### Requirement: Minhas turmas leva o Mestre ao painel do dia da sua aula

A App 09 SHALL oferecer, em **Minhas turmas**, o caminho para o **painel do dia** da aula do
Mestre. O painel é operado na **App 03** (`RN-02-20`), e a App 09 NEVER SHALL reconstruí-lo:
ela apenas leva o Mestre até lá, na aula que ele abriu.

O caminho SHALL aparecer apenas na aula **em andamento** — aquela cuja janela de data e horários
contém o instante da consulta. Aula futura, já realizada ou cancelada NEVER SHALL oferecê-lo,
porque não há encontro a acompanhar. (`RF-09-50`, `RF-09-42`, `RN-02-20`, PRD-09 §6.6)

#### Scenario: A aula em andamento oferece o caminho do painel

- **WHEN** o Mestre abre Minhas turmas durante a janela de uma aula dele
- **THEN** aquela aula apresenta o caminho para o painel do dia dela, na App 03

#### Scenario: Aula fora da janela não oferece o caminho

- **WHEN** a turma listada é de uma aula futura ou já realizada
- **THEN** o caminho para o painel do dia não é oferecido naquela aula

#### Scenario: A App 09 não reconstrói o painel

- **WHEN** o Mestre segue o caminho do painel do dia
- **THEN** ele chega ao painel operado na App 03, e a App 09 não apresenta cópia própria dele

### Requirement: O Mestre confirma a presença e lança a ocorrência de conduta

A App 09 SHALL apresentar, na tela da aula aberta pelo botão **Presença e ocorrência**, a lista
dos **presentes nesta aula** — os Guerreiros e Guerreiras com presença registrada e não
anulada, cada um por **avatar desenhado, nick e nome**, com a **hora** e o **modo** da comprovação
(reconhecimento ou confirmação). Aula sem presença SHALL apresentar mensagem de lista vazia; a
falha da leitura SHALL ser dita em linguagem simples sem impedir os formulários da tela
(`RF-09-145`, `RN-09-18`).

A App 09 SHALL permitir ao Mestre **confirmar a presença** de um Guerreiro(a) no encontro dele,
suprindo o que não foi capturado — a presença confirmada SHALL passar a aparecer na lista dos
presentes —, e **lançar a ocorrência de conduta** escolhendo a atividade e escrevendo o motivo
em texto livre.

Nos dois formulários, o Mestre SHALL informar o Guerreiro(a) **digitando o nick**, sem
distinção de maiúsculas e minúsculas, entre os Guerreiros e Guerreiras ativos das comunidades
dele; NEVER SHALL ser pedido identificador técnico. Nick vazio ou não encontrado SHALL ser
recusado na tela, em linguagem simples, sem envio ao núcleo (`RF-09-45`, `RF-09-46`,
`RN-09-18`).

A tela da ocorrência NEVER SHALL pedir o **valor** do débito — ele é fixo na tabela do
documento 11 §5 — nem item de catálogo do Código de Conduta. Ela SHALL deixar claro que o
lançamento vale **no ato**, sem revisão de outro Admin (`RN-09-09`), e SHALL apresentar em
linguagem simples a recusa por teto da aula alcançado. (`RF-09-45`, `RF-09-46`, `RF-09-145`,
`RN-09-09`, `RN-09-18`)

#### Scenario: A tela da aula lista os presentes

- **WHEN** o Mestre abre Presença e ocorrência de uma aula com presenças registradas
- **THEN** a aplicação lista cada presente por avatar desenhado, nick e nome, com a hora e o
  modo

#### Scenario: Presente sem nome cadastrado

- **WHEN** um dos presentes não tem nome cadastrado
- **THEN** a aplicação o lista pelo avatar e pelo nick, com a marca "sem nome" no lugar do nome

#### Scenario: Aula sem presença diz que a lista está vazia

- **WHEN** o Mestre abre Presença e ocorrência de uma aula sem presença registrada
- **THEN** a aplicação diz que nenhuma presença foi registrada nesta aula

#### Scenario: A falha da leitura não trava a tela

- **WHEN** a leitura das presenças falha
- **THEN** a aplicação diz em linguagem simples que não conseguiu carregar os presentes, e os
  formulários de presença e ocorrência seguem disponíveis

#### Scenario: O Mestre confirma a presença que faltou

- **WHEN** o Mestre digita o nick de um Guerreiro(a) da turma dele e confirma a presença
- **THEN** a aplicação registra a presença por confirmação e a mostra na lista do encontro

#### Scenario: O Guerreiro(a) é informado pelo nick digitado

- **WHEN** o Mestre digita o nick do Guerreiro(a), com quaisquer maiúsculas, na presença ou na
  ocorrência
- **THEN** a aplicação envia o registro daquele Guerreiro(a), sem pedir identificador técnico

#### Scenario: Nick não encontrado é recusado na tela

- **WHEN** o Mestre digita um nick que não corresponde a nenhum Guerreiro(a) das comunidades
  dele
- **THEN** a aplicação diz que não encontrou esse nick e nada é enviado ao núcleo

#### Scenario: Enviar sem o nick é impedido

- **WHEN** o Mestre tenta confirmar a presença ou lançar a ocorrência sem digitar o nick
- **THEN** a aplicação impede o envio e diz que é preciso informar o nick do Guerreiro(a)

#### Scenario: O Mestre lança a ocorrência sem arbitrar valor

- **WHEN** o Mestre lança uma ocorrência de conduta escolhendo a atividade e escrevendo o motivo
- **THEN** a aplicação a registra sem pedir valor algum e confirma que o lançamento já está
  efetivado

#### Scenario: A ocorrência exige o motivo

- **WHEN** o Mestre tenta lançar a ocorrência sem escrever o motivo
- **THEN** a aplicação impede o envio e diz que o motivo é obrigatório

#### Scenario: O teto da aula é explicado em linguagem simples

- **WHEN** o núcleo recusa a ocorrência porque o Guerreiro(a) já alcançou o teto da aula
- **THEN** a aplicação diz que o limite daquele encontro foi alcançado, sem código nem jargão

### Requirement: O Mestre escreve o conteúdo da missão

A App 09 SHALL oferecer ao Mestre autor, dentro da missão, a escrita do **conteúdo**: texto
formatado com imagens, link para vídeo hospedado fora da plataforma, e o envio de vídeo e de
arquivo de apoio. A aplicação SHALL apresentar o conteúdo já escrito na ordem declarada e
permitir reordená-lo, alterá-lo e removê-lo em **qualquer situação da
trilha**, publicada inclusive. Nenhum campo SHALL pedir código,
HTML, marcação ou configuração técnica, e NEVER SHALL oferecer a escrita em missão de trilha de
outro Mestre. A aplicação SHALL salvar o rascunho do texto automaticamente, de modo que queda de
rede NEVER SHALL perder o que já foi escrito. (`RF-09-14`, `RF-09-15`, `RF-09-24`,
`RF-09-123`, `RF-09-124`, `RF-09-126`, `RN-09-16`, PRD-09 §§6.3, 10)

#### Scenario: Mestre escreve o texto da missão

- **WHEN** o Mestre autor escreve o texto da missão e confirma
- **THEN** a aplicação grava o conteúdo no núcleo e passa a apresentá-lo na missão

#### Scenario: Mestre aponta vídeo hospedado fora

- **WHEN** o Mestre autor informa o endereço de um vídeo hospedado fora da plataforma
- **THEN** a aplicação grava o link como conteúdo, sem enviar arquivo algum

#### Scenario: Conteúdo de terceiro pede a fonte na própria tela

- **WHEN** o Mestre autor marca o conteúdo como de terceiro
- **THEN** a aplicação pede a fonte em campo de texto e não confirma sem ela

#### Scenario: Rascunho sobrevive à queda de rede

- **WHEN** a rede cai enquanto o Mestre autor escreve o texto da missão
- **THEN** o que foi escrito permanece, e a aplicação retoma dali quando a rede volta

#### Scenario: Nenhum campo pede jargão técnico

- **WHEN** o Mestre autor percorre a tela de conteúdo inteira
- **THEN** nenhum campo pede código, HTML, marcação nem configuração técnica

A aplicação SHALL apresentar o conteúdo já gravado toda vez que o Mestre autor volta à missão,
em sessão nova inclusive, e não apenas dentro da sessão em que foi escrito: a lista de
conteúdo NEVER SHALL aparecer vazia quando a missão tem conteúdo gravado. (`RF-09-14`,
`RF-09-15`)

#### Scenario: O conteúdo gravado reabre em sessão nova

- **WHEN** o Mestre autor anexou uma imagem como conteúdo da missão, saiu da aplicação e volta
  à mesma missão
- **THEN** a tela apresenta a imagem já gravada na lista de conteúdo, e não uma lista vazia

#### Scenario: Vários conteúdos de tipos diferentes reabrem juntos

- **WHEN** o Mestre autor declarou texto, imagem e vídeo na mesma missão e volta a ela em
  sessão nova
- **THEN** a tela apresenta os três, na ordem em que foram declarados

#### Scenario: Corrigir e remover alcançam a trilha publicada

- **WHEN** o Mestre autor corrige o texto de um conteúdo e remove outro, numa missão de trilha
  já publicada
- **THEN** a aplicação grava as duas operações, sem pedir que a trilha seja despublicada

### Requirement: O Mestre envia vídeo e arquivo com progresso visível

A App 09 SHALL enviar vídeo e arquivo de apoio pela **sessão retomável** que o núcleo abre,
apresentando o **progresso** do envio enquanto ele corre. Caindo a rede, a aplicação SHALL
retomar do ponto já enviado, e NEVER SHALL recomeçar do zero. A recusa por formato fora da
lista e a recusa por tamanho acima do teto SHALL ser apresentadas em **linguagem simples**,
dizendo o tamanho do arquivo e o limite do tipo, sem código de erro nem jargão. (`RF-09-16`,
`RF-09-17`, `RF-09-18`, `RF-09-19`, `RF-09-115`, PRD-09 §10)

#### Scenario: Envio mostra o progresso

- **WHEN** o Mestre autor envia um vídeo de 180 MB
- **THEN** a aplicação apresenta o progresso do envio até a confirmação

#### Scenario: Queda de rede retoma o envio

- **WHEN** a rede cai no meio do envio e volta
- **THEN** a aplicação retoma do ponto já enviado, sem recomeçar

#### Scenario: Arquivo grande demais é recusado em linguagem simples

- **WHEN** o Mestre autor escolhe um vídeo de 240 MB
- **THEN** a aplicação diz que o vídeo tem 240 MB e o limite é 200 MB, sem código de erro

#### Scenario: Formato fora da lista é recusado em linguagem simples

- **WHEN** o Mestre autor escolhe um arquivo que não está na lista aceita
- **THEN** a aplicação diz quais formatos aceita, sem jargão técnico

### Requirement: O Mestre declara a bibliografia da missão

A App 09 SHALL oferecer ao Mestre autor, dentro da missão, a declaração da **bibliografia** —
título e capítulo em texto — e, **opcionalmente**, o apontamento de um **exemplar do acervo**
escolhido de uma lista, nunca digitado como identificador. A aplicação SHALL apresentar as
entradas já declaradas e permitir acrescentar e remover. Havendo vínculo, a aplicação SHALL
apresentar ao Mestre a disponibilidade do exemplar e o Apoiador creditado; não havendo, NEVER
SHALL apresentar nem pedir nenhum dos dois. (`RF-09-21`, `RF-09-22`, `RF-09-23`)

#### Scenario: Mestre declara bibliografia sem apontar exemplar

- **WHEN** o Mestre autor informa título e capítulo e confirma sem escolher exemplar
- **THEN** a aplicação grava a entrada e a apresenta sem disponibilidade nem crédito

#### Scenario: Mestre aponta o exemplar do acervo

- **WHEN** o Mestre autor escolhe um exemplar da lista do acervo e confirma
- **THEN** a aplicação grava a entrada com o vínculo e passa a apresentar a disponibilidade

#### Scenario: O Apoiador creditado não é digitado

- **WHEN** o Mestre autor declara bibliografia vinculada a exemplar
- **THEN** a aplicação apresenta o Apoiador que o núcleo devolveu, e não oferece campo para digitá-lo

A aplicação SHALL apresentar as entradas de bibliografia já gravadas toda vez que o Mestre
autor volta à missão, em sessão nova inclusive, e não apenas dentro da sessão em que foram
declaradas. (`RF-09-21`)

#### Scenario: A bibliografia gravada reabre em sessão nova

- **WHEN** o Mestre autor declarou duas entradas de bibliografia numa missão, saiu da
  aplicação e volta a ela
- **THEN** a tela apresenta as duas entradas já declaradas, e não uma lista vazia

### Requirement: O Mestre pré-visualiza a missão como o Guerreiro(a) a verá

A App 09 SHALL oferecer ao Mestre autor a **pré-visualização** da missão, apresentando-a na
ordem e na forma em que o Guerreiro(a) a encontrará, antes de a trilha ser publicada. A
pré-visualização NEVER SHALL gravar coisa alguma e NEVER SHALL alterar a situação da trilha. A
pré-visualização SHALL refletir o que foi gravado em **qualquer sessão anterior**, não só o
declarado na sessão corrente.

A pré-visualização SHALL apresentar: o **título** da missão; se ela é **opcional**, no mesmo
aviso que o Guerreiro(a) recebe; o **conteúdo** na ordem disposta, com o texto legível e a
imagem e o vídeo **exibidos** — nunca descritos por frase nem pela referência do armazenamento
—; o **crédito ao autor** e a **licença**; a **bibliografia**, com título e capítulo; as
**atividades** declaradas, que é por elas que o Guerreiro(a) entrega a produção; e o **desafio
de desbloqueio**, ou a **sondagem**, em leitura — com a **imagem** que a pergunta do quiz
tiver, e não só o enunciado e as alternativas. Conteúdo cujo envio não foi concluído SHALL ser
dito pendente, nunca apresentado como quebrado. A pré-visualização NEVER SHALL apresentar menos
do que o Guerreiro(a) verá naquela missão. (`RF-09-25`, `RF-09-14`, `RF-09-15`, `RF-09-21`,
`RF-09-26`, `RF-09-81`, `RF-09-119`)

#### Scenario: Mestre pré-visualiza antes de publicar

- **WHEN** o Mestre autor abre a pré-visualização de uma missão de trilha em rascunho
- **THEN** a aplicação apresenta o conteúdo e a bibliografia como o Guerreiro(a) os verá

#### Scenario: A pré-visualização não grava nada

- **WHEN** o Mestre autor fecha a pré-visualização
- **THEN** nada foi gravado e a situação da trilha permanece inalterada

#### Scenario: A pré-visualização reflete conteúdo gravado em sessão anterior

- **WHEN** o Mestre autor declarou conteúdo numa sessão anterior e abre a pré-visualização em
  sessão nova, sem declarar nada antes
- **THEN** a pré-visualização apresenta o conteúdo já gravado, e não a mensagem de que a missão
  ainda não tem conteúdo

#### Scenario: A pré-visualização apresenta as atividades declaradas

- **WHEN** o Mestre autor abre a pré-visualização de uma missão que tem atividades declaradas
- **THEN** as atividades aparecem, como o Guerreiro(a) as encontrará ao entregar a produção

#### Scenario: A imagem enviada aparece como imagem

- **WHEN** o Mestre autor abre a pré-visualização de uma missão cujo conteúdo tem imagem com
  envio confirmado
- **THEN** a imagem é exibida, e nenhuma referência de armazenamento nem frase a substitui

#### Scenario: Envio não concluído é dito pendente

- **WHEN** a missão tem conteúdo de arquivo cujo envio nunca foi confirmado
- **THEN** a pré-visualização diz que o envio está pendente, sem apresentar arquivo quebrado

#### Scenario: A pré-visualização apresenta o desbloqueio e a obrigatoriedade

- **WHEN** o Mestre autor abre a pré-visualização de uma missão opcional com desafio de
  desbloqueio declarado
- **THEN** o aviso de missão opcional e o desafio de desbloqueio aparecem, em leitura

#### Scenario: A pré-visualização apresenta a imagem da pergunta do quiz

- **WHEN** o Mestre autor abre a pré-visualização de uma missão de sondagem, ou com desafio de
  desbloqueio em quiz, cuja pergunta tem imagem
- **THEN** a imagem aparece junto do enunciado daquela pergunta, como o Guerreiro(a) a verá

### Requirement: A mídia exibida pela App 09 usa moldura de tamanho fixo

Toda imagem e todo vídeo que a App 09 busca do núcleo em bytes — o conteúdo da missão na
pré-visualização, a imagem da pergunta do quiz na pré-visualização e a imagem da pergunta na
edição do desafio de desbloqueio — SHALL ser exibidos numa moldura de **tamanho fixo**, igual
para os três casos, sem crescer além dela: a imagem ou o vídeo inteiro cabe dentro da moldura,
sem ser cortado para preenchê-la, e o espaço que sobrar fica em branco. (`RF-09-25`,
`RF-09-119`, decisão do fundador de 2026-09-17)

A **imagem** na moldura — nas três telas acima, no conteúdo exibido no cadastro da missão e na
comprovação em foto dos desbloqueios pendentes — SHALL ser um controle que, acionado por toque,
clique ou teclado, a abre **inteira, sem corte, no maior tamanho que a tela comporta**, sobre a
tela atual; fecha pelo botão **"Fechar"**, pela tecla `Esc` e pelo toque fora dela, devolvendo o
foco à imagem. O **vídeo** NEVER SHALL ganhar a ampliação. (`RF-09-25`, `RF-09-119`,
`RF-09-132`, decisão do fundador de 2026-11-11)

#### Scenario: Imagem grande cabe na moldura fixa, sem cortar

- **WHEN** o Mestre autor abre a pré-visualização de uma missão cujo conteúdo tem uma foto de
  alta resolução
- **THEN** a foto aparece inteira, dentro da moldura de tamanho fixo, sem estourar o layout

#### Scenario: Vídeo usa a mesma moldura da imagem

- **WHEN** o Mestre autor abre a pré-visualização de uma missão cujo conteúdo tem vídeo
- **THEN** o vídeo aparece na mesma moldura de tamanho fixo que a imagem usa

#### Scenario: Tocar na imagem a abre em tela cheia

- **WHEN** o Mestre toca numa imagem exibida em moldura fixa — conteúdo, pergunta ou
  comprovação em foto
- **THEN** a imagem abre inteira, sem corte, no maior tamanho que a tela comporta

#### Scenario: A imagem ampliada fecha e devolve o foco

- **WHEN** a imagem está ampliada e o Mestre aciona "Fechar", tecla `Esc` ou toca fora dela
- **THEN** a imagem ampliada fecha e o foco volta à imagem na moldura

#### Scenario: A moldura não amplia ao ser tocada

- **WHEN** o Mestre toca num vídeo exibido em moldura fixa
- **THEN** a moldura não amplia o vídeo; só os controles nativos dele respondem

#### Scenario: A imagem anexada na edição do desafio usa a mesma moldura

- **WHEN** o Mestre autor abre o quiz de uma pergunta que tem imagem anexada
- **THEN** a imagem aparece na mesma moldura de tamanho fixo que a pré-visualização usa

### Requirement: A App 09 monta o desafio de desbloqueio da missão

A aplicação SHALL permitir ao **Mestre autor** montar o **desafio de desbloqueio** de cada
missão da trilha que ele autora, escolhendo entre **quiz** e **desafio prático**. A tela SHALL
dizer que é esse desafio que **abre a missão seguinte** para o Guerreiro(a). Missão que ainda
**não tem** desafio declarado SHALL ser sinalizada na bancada, sem impedir a publicação da
trilha. Trilha de outro Mestre NEVER SHALL ser oferecida para edição.

No **quiz**, a tela SHALL permitir **acrescentar e remover perguntas**, sem limite de
quantidade, cada uma com o seu enunciado, quatro alternativas e a indicação de qual é a
correta, e SHALL preservar a ordem em que o Mestre as dispôs. A tela SHALL impedir a gravação
de um quiz **sem nenhuma pergunta**, dizendo o que falta. O resumo do bloco recolhível SHALL
dizer **quantas perguntas** o quiz tem. A tela SHALL dizer ao Mestre que **passa quem acerta ao
menos 60%** das perguntas, para que ele saiba o efeito de quantas escreve. (`RF-09-26`,
`RF-09-118`, `RN-09-43`)

Cada pergunta SHALL poder ser **gravada isoladamente**, sem que o Mestre grave o quiz inteiro:
a tela SHALL oferecer a gravação **na própria pergunta** e SHALL mostrar, nela, a **marca de
gravação** daquele ato. A recusa de uma pergunta SHALL ser mostrada **naquela pergunta** e
NEVER SHALL apagar nem esconder o que o Mestre escreveu nas outras. A recusa SHALL chegar com o
**motivo** que o núcleo deu — o que falta na pergunta —, nunca como falha genérica.
(`RF-09-120`, `RN-09-44`)

A tela SHALL **reabrir o desafio já declarado** toda vez que o Mestre autor volta à missão,
em sessão nova inclusive: o tipo escolhido, o enunciado do prático e, no quiz, cada pergunta
com o seu enunciado, as quatro alternativas, a **alternativa correta marcada** e a imagem que
ela tem. A tela NEVER SHALL apresentar como "sem desafio" missão que tem desafio declarado,
nem no bloco nem no resumo da linha. Gravar de novo para corrigir texto NEVER SHALL, por si,
descartar pergunta ou imagem que o Mestre não removeu. (`RF-09-26`, `RF-09-118`, `RF-09-119`)

Cada pergunta do quiz SHALL oferecer **anexar uma imagem**, sempre opcional, e a tela SHALL
dizer o **teto de 1 MB** e os **formatos aceitos** antes do envio. Durante o envio a tela SHALL
mostrar o **progresso**; recusado o arquivo, SHALL dizer o motivo em linguagem do Mestre — o
formato que chegou e os aceitos, ou o tamanho e o teto —, sem apagar o que ele já escreveu na
pergunta. Pergunta que já tem imagem SHALL permitir **trocá-la** e **removê-la**, e a imagem
anexada SHALL **permanecer** quando o Mestre grava o desafio de novo para corrigir texto. A
tela NEVER SHALL exigir habilidade técnica: nem formato digitado, nem redimensionamento, nem
endereço de arquivo. (`RF-09-119`, decisão do fundador de 2026-09-11)

Anexar imagem a pergunta **ainda não gravada** SHALL ser **um gesto só**: escolhido o arquivo,
a tela SHALL gravar a pergunta e emendar o envio, sem pedir ao Mestre que grave antes. Estando
a pergunta **incompleta**, a tela SHALL dizer o que falta nela e NEVER SHALL abrir envio algum.
(`RF-09-120`, `RN-09-44`, decisão do fundador de 2026-09-12)

A imagem anexada SHALL ser **exibida ao Mestre autor** na pergunta a que pertence, e não
apenas anunciada em texto: o Mestre SHALL ver o que o Guerreiro(a) verá. A imagem que não
carregar NEVER SHALL impedir o Mestre de ler, corrigir ou gravar a pergunta — a tela diz que
não abriu e segue utilizável. (`RF-09-119`)

Na missão marcada como **sondagem**, a tela SHALL apresentá-la **como sondagem**, e não como
desbloqueio comum: o bloco SHALL se chamar **Sondagem**, SHALL dizer que ela **abre a trilha**
e mostra ao Mestre de onde a turma parte, e SHALL dizer que **não há passar nem reprovar** —
a trilha abre assim que o Guerreiro(a) responde. A tela NEVER SHALL anunciar o corte de 60%
na sondagem, porque ele não se aplica a ela (`RN-05-46`), e NEVER SHALL oferecer a escolha
entre quiz e desafio prático, porque a sondagem é **na forma de quiz** (`RF-09-81`). O aviso
de sondagem sem perguntas e o resumo da linha SHALL usar o mesmo vocabulário. A gravação por
pergunta e o anexo da imagem num gesto só SHALL valer na sondagem exatamente como no
desbloqueio. (`RF-09-81`, `RN-09-30`, `RF-09-120`)

#### Scenario: O Mestre autor monta o desafio da sua missão

- **WHEN** o Mestre autor abre uma missão da sua trilha e monta o desafio de desbloqueio
- **THEN** a aplicação grava o desafio e a missão passa a exibi-lo

#### Scenario: O Mestre acrescenta e remove perguntas do quiz

- **WHEN** o Mestre autor acrescenta três perguntas ao quiz e remove a segunda
- **THEN** a tela mantém as duas restantes na ordem em que ficaram, e grava só elas

#### Scenario: O Mestre grava uma pergunta sem gravar as outras

- **WHEN** o Mestre autor corrige o enunciado da segunda pergunta e usa a gravação daquela
  pergunta
- **THEN** a tela grava só ela, mostra nela a marca de gravação, e o que está escrito nas
  outras perguntas permanece como estava

#### Scenario: A recusa de uma pergunta não derruba as outras

- **WHEN** o Mestre autor tenta gravar uma pergunta a que falta uma alternativa
- **THEN** a tela mostra o motivo naquela pergunta e o que ele escreveu nas demais permanece
  na tela

#### Scenario: Quiz sem pergunta não grava

- **WHEN** o Mestre autor escolhe quiz e tenta gravar sem nenhuma pergunta
- **THEN** a tela recusa a gravação e diz que o quiz precisa de ao menos uma pergunta

#### Scenario: O quiz declarado reabre preenchido em sessão nova

- **WHEN** o Mestre autor declarou um quiz, saiu da aplicação e volta à mesma missão
- **THEN** a tela apresenta as perguntas declaradas, com as alternativas e a correta marcada,
  e não um formulário vazio

#### Scenario: O resumo da linha reflete o desafio declarado em sessão nova

- **WHEN** o Mestre autor volta à trilha cuja missão tem quiz de três perguntas declarado
- **THEN** o resumo da linha diz que o quiz tem três perguntas, e não que a missão está sem
  desafio

#### Scenario: O desafio prático reabre com o enunciado declarado

- **WHEN** o Mestre autor declarou um desafio prático, saiu da aplicação e volta à missão
- **THEN** a tela apresenta o tipo prático escolhido e o enunciado declarado

#### Scenario: O Mestre anexa a imagem de uma pergunta

- **WHEN** o Mestre autor escolhe uma imagem para a terceira pergunta do quiz
- **THEN** a tela mostra o progresso do envio e, ao fim, a pergunta passa a exibir a imagem
  anexada

#### Scenario: Anexar imagem a pergunta nova grava a pergunta sozinha

- **WHEN** o Mestre autor acrescenta uma pergunta completa, ainda não gravada, e escolhe uma
  imagem para ela
- **THEN** a tela grava a pergunta e envia a imagem na sequência, sem pedir que ele grave o
  desafio antes

#### Scenario: Anexar imagem a pergunta incompleta diz o que falta

- **WHEN** o Mestre autor escolhe uma imagem para uma pergunta a que ainda falta a alternativa
  correta
- **THEN** a tela diz o que falta naquela pergunta e nenhum envio é aberto

#### Scenario: Imagem recusada explica o motivo sem perder o que foi escrito

- **WHEN** o Mestre autor escolhe uma imagem de 4 MB para uma pergunta
- **THEN** a tela diz o tamanho do arquivo e o teto de 1 MB, e o enunciado e as alternativas já
  escritos permanecem na tela

#### Scenario: Corrigir o texto não apaga a imagem

- **WHEN** o Mestre autor corrige o enunciado de uma pergunta com imagem e grava o desafio de
  novo
- **THEN** a pergunta continua com a mesma imagem, sem novo envio

#### Scenario: O Mestre remove a imagem de uma pergunta

- **WHEN** o Mestre autor remove a imagem de uma pergunta e grava o desafio
- **THEN** a pergunta passa a constar sem imagem

#### Scenario: O Mestre autor vê a imagem que anexou

- **WHEN** o Mestre autor abre uma missão cujo quiz tem pergunta com imagem
- **THEN** a tela exibe a imagem naquela pergunta, e não apenas a informação de que ela existe

#### Scenario: Imagem que não abre não trava a edição

- **WHEN** o Mestre autor abre o quiz e a imagem de uma pergunta não carrega
- **THEN** a tela avisa que aquela imagem não abriu e o Mestre segue podendo corrigir e gravar
  a pergunta

#### Scenario: O Mestre anexa imagem a pergunta declarada em sessão anterior

- **WHEN** o Mestre autor volta à missão em sessão nova e escolhe uma imagem para uma pergunta
  já declarada
- **THEN** a tela envia a imagem daquela pergunta, sem exigir que ele grave o desafio de novo
  antes

#### Scenario: O resumo diz quantas perguntas o quiz tem

- **WHEN** o Mestre autor recolhe o bloco do desafio de desbloqueio de uma missão com quiz de
  oito perguntas
- **THEN** o resumo do bloco diz que o quiz tem oito perguntas

#### Scenario: A bancada sinaliza a missão sem desafio

- **WHEN** o Mestre autor abre uma trilha com missão que ainda não declarou desafio
- **THEN** a missão vem sinalizada como sem desafio, e a trilha segue publicável

#### Scenario: A sondagem é apresentada como sondagem

- **WHEN** o Mestre autor abre o bloco do desafio na missão marcada como sondagem
- **THEN** o bloco se chama Sondagem e diz que ela abre a trilha e mostra de onde a turma parte

#### Scenario: A sondagem grava pergunta a pergunta como qualquer quiz

- **WHEN** o Mestre autor corrige uma pergunta da sondagem e usa a gravação daquela pergunta
- **THEN** a tela grava só ela, com a mesma marca e as mesmas recusas do quiz do desbloqueio

#### Scenario: A sondagem não anuncia o corte de 60%

- **WHEN** o Mestre autor monta as perguntas da sondagem
- **THEN** a tela diz que não há passar nem reprovar e que a trilha abre quando o Guerreiro(a)
  responde, e em nenhum lugar anuncia o corte de 60%

#### Scenario: A sondagem não oferece desafio prático

- **WHEN** o Mestre autor abre o bloco da sondagem
- **THEN** a escolha entre quiz e desafio prático não é oferecida, e as perguntas são montadas
  direto

#### Scenario: A sondagem sem perguntas é dita como sondagem

- **WHEN** o Mestre autor abre a missão de sondagem que ainda não tem pergunta declarada
- **THEN** o aviso e o resumo da linha dizem que a sondagem ainda não tem perguntas

#### Scenario: Trilha de outro Mestre não é editável

- **WHEN** o Mestre abre uma trilha de que não é autor
- **THEN** nenhuma ação de montar ou alterar o desafio de desbloqueio é oferecida

### Requirement: A App 09 mostra ao Mestre autor os desafios práticos a julgar

A aplicação SHALL listar ao **Mestre autor** os **desafios práticos declarados como cumpridos**
pelos Guerreiros e Guerreiras das suas trilhas e ainda **não julgados**, cada um com o
Guerreiro(a), a missão e quando foi declarado. Declaração de trilha de outro Mestre NEVER SHALL
aparecer nesta lista.

Cada pendência SHALL trazer, junto disso, **a produção entregue** e o **critério de aceite** que
o próprio Mestre declarou no desafio — julgar sem ver o que foi entregue é julgar às cegas, e o
critério é o que ele escreveu para julgar por ele. A tela SHALL **apresentar** a comprovação
conforme a forma dela: o corpo escrito e o endereço como texto, e a **imagem**, o **áudio** e o
**vídeo** exibidos ou tocados na própria bancada, buscando os bytes do núcleo. O **arquivo** que
não se exibe SHALL vir com o controle de abri-lo. A declaração de **entrega no encontro** SHALL
ser dita como tal — que o Guerreiro(a) vai entregar presencialmente —, e NEVER SHALL ser
apresentada como entrega faltando. A declaração **sem texto nem arquivo** SHALL dizer o que
de fato aconteceu: no prático **sem forma declarada**, que nada foi pedido; na forma em
**mídia**, que o arquivo **não chegou** e que o Guerreiro(a) ainda pode enviá-lo até o
julgamento — e NEVER SHALL afirmar envio em andamento que não existe. A mídia que **não
carrega** NEVER SHALL impedir o julgamento: a tela SHALL dizer que não abriu e seguir permitindo julgar. (`RF-09-26`,
`RF-09-132`, `RF-09-130`, `RF-05-93`, `RF-05-13`, `RF-05-14`)

#### Scenario: A lista traz o que espera julgamento

- **WHEN** o Mestre autor abre a bancada dos desafios práticos
- **THEN** vê as declarações ainda não julgadas das suas trilhas, com Guerreiro(a), missão e
  data

#### Scenario: A produção entregue aparece na bancada

- **WHEN** o Mestre autor abre a bancada e uma pendência traz comprovação em imagem
- **THEN** a imagem é exibida na própria bancada, ao lado do critério de aceite que ele
  declarou

#### Scenario: A comprovação escrita aparece como texto

- **WHEN** a pendência traz comprovação em texto ou em link externo
- **THEN** a tela apresenta o corpo escrito ou o endereço, sem exigir que o Mestre o abra em
  outro lugar

#### Scenario: A entrega no encontro é dita como tal

- **WHEN** a pendência é uma declaração de entrega ao Mestre no encontro
- **THEN** a tela diz que a entrega é presencial, e não a apresenta como comprovação faltando

#### Scenario: A mídia que não carrega não impede julgar

- **WHEN** os bytes da comprovação não chegam
- **THEN** a tela diz que a mídia não abriu e os controles de julgamento seguem disponíveis

#### Scenario: Julgar abre a missão seguinte para aquele Guerreiro(a)

- **WHEN** o Mestre autor julga que um Guerreiro(a) cumpriu o desafio prático
- **THEN** a declaração sai da lista e a missão seguinte abre para aquele Guerreiro(a)

#### Scenario: Declaração de trilha alheia não aparece

- **WHEN** o Mestre abre a bancada dos desafios práticos
- **THEN** nenhuma declaração de trilha de que ele não é autor é listada

#### Scenario: Prático sem forma declarada, declarado sem comprovação

- **WHEN** a pendência é de um prático sem forma declarada e não traz texto nem arquivo
- **THEN** a tela diz que o desafio não pedia comprovação, e os controles de julgamento seguem
  disponíveis

#### Scenario: Mídia cujo arquivo não chegou

- **WHEN** a pendência é de um prático em mídia e não traz arquivo nem entrega no encontro
- **THEN** a tela diz que o arquivo não chegou e que o Guerreiro(a) ainda pode enviá-lo, sem
  dizer que um envio está em andamento

### Requirement: A App 09 mostra ao Mestre autor as criações originais a validar

A App 09 SHALL apresentar ao Mestre em sessão as criações originais **entregues** nas trilhas de
que ele é **autor**, cada uma com a **trilha**, o **critério de validação** que ele mesmo
declarou na culminância, a **produção entregue** e a **autoria creditada**. Na modalidade de
equipe, a lista SHALL trazer **cada integrante com o papel** que teve na entrega. A lista NEVER
SHALL alcançar criação de trilha de outro Mestre. (`RF-09-31`, `RF-09-32`)

#### Scenario: A fila traz as criações entregues das trilhas do Mestre autor

- **WHEN** o Mestre autor abre as criações originais a validar
- **THEN** a tela lista as entregues nas trilhas dele, com a produção e a autoria de cada uma

#### Scenario: A fila mostra o critério que o próprio Mestre declarou

- **WHEN** o Mestre autor abre uma criação a validar
- **THEN** a tela mostra o critério de validação declarado por ele na culminância daquela trilha

#### Scenario: Criação em equipe traz o papel de cada integrante

- **WHEN** a criação a validar foi entregue por uma equipe da trilha
- **THEN** a tela traz cada integrante creditado com o papel que teve

#### Scenario: Criação de trilha de outro Mestre não aparece

- **WHEN** existe criação original entregue numa trilha de que o Mestre não é autor
- **THEN** ela não aparece na fila dele

### Requirement: O Mestre autor valida a criação, creditando autoria e badge

A App 09 SHALL permitir ao Mestre autor **validar** a criação original entregue. Validada, a
tela SHALL informar que a autoria foi creditada e o **badge de autoria** liberado a cada
creditado, e a criação SHALL sair da fila. A App 09 NEVER SHALL oferecer ao Mestre editar a
produção entregue nem reatribuir a autoria. (`RF-09-31`, `RN-09-04`)

#### Scenario: Validação credita a autoria e libera o badge

- **WHEN** o Mestre autor valida uma criação original entregue
- **THEN** a tela confirma que a autoria foi creditada e o badge de autoria liberado, e a criação
  sai da fila

#### Scenario: A App 09 não edita a produção nem a autoria

- **WHEN** o Mestre autor abre uma criação a validar
- **THEN** a tela não oferece alterar a produção entregue nem reatribuir a autoria

### Requirement: O Mestre autor devolve a criação com motivo, sem tirar a autoria

A App 09 SHALL permitir ao Mestre autor **devolver** a criação original para ajuste, exigindo o
**motivo** escrito em linguagem simples — é ele que o Guerreiro(a) lerá na App 05. Devolução sem
motivo NEVER SHALL ser aceita. A devolução NEVER SHALL alterar a autoria do registro.
(`RF-09-34`, `RF-05-42`, `RN-09-04`)

#### Scenario: Devolução exige o motivo

- **WHEN** o Mestre autor tenta devolver uma criação sem escrever o motivo
- **THEN** a tela recusa a devolução e pede o motivo

#### Scenario: Devolução com motivo preserva a autoria

- **WHEN** o Mestre autor devolve a criação escrevendo o motivo
- **THEN** a criação volta ao Guerreiro(a) com o motivo, e a autoria permanece a mesma

### Requirement: A App 09 informa que a criação validada só vai à vitrine com autorização

A App 09 SHALL informar ao Mestre, na tela da criação validada, que ela só aparece na **vitrine
pública** quando **todos os creditados** têm autorização de divulgação vigente do responsável, e
que sem ela a criação existe apenas no portfólio do Guerreiro(a). A App 09 NEVER SHALL oferecer
ao Mestre conceder, alterar ou revogar essa autorização — é ato do responsável. (`RF-09-33`,
`RN-09-19`)

#### Scenario: A tela diz o que falta para a criação ir à vitrine

- **WHEN** o Mestre valida uma criação de Guerreiro(a) sem autorização de divulgação vigente
- **THEN** a tela informa que ela não irá à vitrine enquanto faltar a autorização do responsável

#### Scenario: A App 09 não altera a autorização de divulgação

- **WHEN** o Mestre vê uma criação validada dependente de autorização
- **THEN** a tela não oferece conceder nem revogar a autorização

### Requirement: A App 09 mostra ao Mestre autor os desafios extras a validar

A App 09 SHALL apresentar ao Mestre em sessão os desafios extras **em validação** propostos
para as trilhas de que ele é **autor**, cada um com a **trilha**, a **missão** quando houver, a
**modalidade**, a **recompensa e a quantidade**, o **critério de atribuição**, os **pontos
extras**, o **formato**, o **custeio** e a **vigência**. Desafio de trilha de outro Mestre NEVER
SHALL aparecer nesta lista. A tela NEVER SHALL identificar Guerreiro(a): do direcionado exibe o
**nick como o proponente o digitou**, e nada mais. (`RF-09-51`, `RN-09-11`, `RN-14-20`)

#### Scenario: A lista traz o que espera validação

- **WHEN** o Mestre autor abre a área de desafios extras
- **THEN** vê os desafios em validação das suas trilhas, com a recompensa, a quantidade, o
  critério, os pontos extras, o formato, o custeio e a vigência

#### Scenario: Desafio de trilha alheia não aparece

- **WHEN** o Mestre abre a área de desafios extras
- **THEN** nenhum desafio de trilha de que ele não é autor é listado

#### Scenario: O direcionado não identifica ninguém

- **WHEN** a lista traz um desafio direcionado
- **THEN** a tela exibe o nick como o proponente o digitou e nenhum outro dado do destinatário

### Requirement: O Mestre valida o desafio extra com parecer, ou recusa com motivo

A App 09 SHALL permitir ao Mestre autor **validar** um desafio extra da sua trilha escrevendo o
**parecer**, ou **recusá-lo** escrevendo o **motivo**. A tela SHALL exigir o texto em cada um
dos dois atos e SHALL dizer, em linguagem simples, que o validado **segue para a aprovação do
Admin** e que o recusado **não chega a ela**. Tratado o desafio, ele SHALL sair da lista do que
há por validar. (`RF-09-51`, `RF-09-52`, `RN-09-11`)

#### Scenario: Validar com parecer manda ao Admin

- **WHEN** o Mestre autor valida um desafio escrevendo o parecer
- **THEN** o desafio sai da lista e a tela informa que ele segue para a aprovação do Admin

#### Scenario: Recusar sem motivo não passa

- **WHEN** o Mestre autor tenta recusar um desafio sem escrever o motivo
- **THEN** a tela recusa o envio e diz que o motivo é exigido

#### Scenario: O recusado não segue para o Admin

- **WHEN** o Mestre autor recusa um desafio com motivo
- **THEN** o desafio sai da lista e a tela informa que ele não chega à aprovação do Admin

### Requirement: O Mestre propõe desafio extra pela App 09

A App 09 SHALL permitir ao Mestre propor um desafio extra vinculado a uma **trilha em
andamento**, presencial ou on-line, declarando a **recompensa**, a **quantidade**, o
**critério de atribuição**, os **pontos extras**, a **vigência** e o **custeio** — **absorção
dele** ou **saldo de recurso já existente** na plataforma. O formulário SHALL recusar pontos
extras acima de **10** dizendo o teto, e no **direcionado** SHALL exigir o **nick do
destinatário** e a **justificativa pedagógica**. A tela NEVER SHALL revelar se o nick existe.
(`RF-09-105`, `RF-09-106`, `RF-09-107`, `RF-09-111`, `RN-09-40`)

#### Scenario: A proposta completa é enviada

- **WHEN** o Mestre preenche a proposta com recompensa, quantidade, critério, pontos extras,
  formato, custeio e vigência, sobre uma trilha em andamento
- **THEN** a proposta é registrada e passa a constar entre as que ele propôs

#### Scenario: Acima de 10 pontos o formulário recusa

- **WHEN** o Mestre declara 11 pontos extras
- **THEN** a tela recusa o envio dizendo que o teto é de 10 pontos

#### Scenario: O direcionado exige a justificativa pedagógica

- **WHEN** o Mestre marca a proposta como direcionada e informa o nick sem a justificativa
  pedagógica
- **THEN** a tela recusa o envio e diz que a justificativa é exigida

#### Scenario: A tela não confirma o nick

- **WHEN** o Mestre envia uma proposta direcionada a um nick qualquer
- **THEN** a proposta é registrada e a tela em momento algum diz se aquele nick existe

### Requirement: A App 09 diz ao Mestre autor que a validação pedagógica foi dispensada

A App 09 SHALL informar ao Mestre, ao propor desafio extra à **trilha de que ele é autor**, que
a **validação pedagógica é dispensada** e que a proposta segue **direto para a aprovação do
Admin**; e, ao propor à trilha de **outro Mestre**, que ela passa antes pela **validação do
Mestre autor** daquela trilha. Em nenhum dos dois casos a tela SHALL sugerir que a **aprovação
do Admin** é dispensada. (`RF-09-108`, `RF-09-109`, `RF-09-110`, `RN-09-41`)

#### Scenario: Na trilha própria a tela anuncia a dispensa

- **WHEN** o Mestre propõe um desafio à trilha de que é autor
- **THEN** a tela informa que a validação pedagógica é dispensada e que a proposta vai à
  aprovação do Admin

#### Scenario: Na trilha alheia a tela anuncia a validação

- **WHEN** o Mestre propõe um desafio à trilha de outro Mestre
- **THEN** a tela informa que a proposta passa antes pela validação do Mestre autor daquela
  trilha

### Requirement: O Mestre acompanha os desafios extras que propôs

A App 09 SHALL listar ao Mestre os desafios extras que ele mesmo **propôs**, cada um com a
**situação** — em validação do Mestre, em aprovação do Admin, publicado ou recusado —, o
**motivo da recusa** quando houver e a **quantidade restante** quando publicado. A lista NEVER
SHALL trazer desafio proposto por outra persona, e NEVER SHALL identificar Guerreiro(a).
(`RF-09-105`, `RF-09-112`, `RN-14-20`)

#### Scenario: A lista mostra a situação de cada proposta

- **WHEN** o Mestre abre a lista do que propôs
- **THEN** vê cada desafio com a situação em que está

#### Scenario: A recusa aparece com o motivo

- **WHEN** um desafio que o Mestre propôs foi recusado
- **THEN** a lista o traz como recusado, com o motivo registrado

#### Scenario: O publicado mostra quanto resta

- **WHEN** um desafio que o Mestre propôs está publicado
- **THEN** a lista traz a quantidade de recompensas restante

### Requirement: O Mestre declara o desafio de coleta da missão

A App 09 SHALL oferecer ao Mestre autor, dentro de cada missão da sua trilha, a declaração do
**desafio de coleta**, com os cinco atributos que o núcleo exige: o **tipo** escolhido no
catálogo de tipos de coleta, a **cadência** — diária, semanal ou mensal —, a **vigência** com
início e fim, a **granularidade exigida** entre os seis níveis do território e **quantos
registros do mesmo período de cadência pontuam**. (`RF-09-27`, `RF-09-28`)

O tipo SHALL ser **escolhido** na lista lida do catálogo, e a aplicação NEVER SHALL oferecer a
criação de tipo novo nem a escolha de tipo desativado — o catálogo é cadastro de Admin. A
aplicação SHALL apresentar, junto do tipo escolhido, a **forma de registro** e a **unidade**
quando houver, para que o Mestre saiba o que o Guerreiro(a) vai medir.

Recusada a declaração pelo núcleo — cadência fora das três, vigência com fim antes do início,
quantidade menor que 1, campo em falta ou tipo desativado —, a aplicação SHALL apresentar o que
está errado em **linguagem simples**, apontando o campo, e NEVER SHALL apresentar código de erro
nem mensagem técnica. (`RN-09-16`)

#### Scenario: O Mestre declara o desafio completo

- **WHEN** o Mestre autor escolhe um tipo do catálogo e declara cadência semanal, vigência,
  granularidade `rua` e um registro que pontua por período
- **THEN** a aplicação grava o desafio na missão e o apresenta entre os desafios dela

#### Scenario: O tipo vem do catálogo, e a aplicação não cria nenhum

- **WHEN** o Mestre abre a declaração do desafio de coleta
- **THEN** a aplicação apresenta os tipos ativos do catálogo para escolha, e nenhuma ação de
  criar tipo novo

#### Scenario: O tipo escolhido mostra o que se mede

- **WHEN** o Mestre escolhe um tipo cuja forma de registro é número
- **THEN** a aplicação apresenta a unidade daquele tipo junto do nome

#### Scenario: A recusa do núcleo vira mensagem simples

- **WHEN** o Mestre declara vigência cujo fim precede o início e o núcleo recusa
- **THEN** a aplicação apresenta em linguagem simples que a data de fim tem de vir depois da de
  início, apontando o campo, sem código de erro

#### Scenario: A declaração não é oferecida em trilha alheia

- **WHEN** um Mestre abre uma missão de trilha de que não é autor
- **THEN** a aplicação não oferece a declaração do desafio de coleta

### Requirement: A App 09 apresenta os desafios de coleta já declarados na trilha

A App 09 SHALL apresentar, em cada missão da trilha do Mestre autor, os **desafios de coleta já
declarados**, com tipo, cadência, vigência, granularidade exigida e quantos registros do período
pontuam — inclusive na trilha em **rascunho**, que é onde eles nascem. Missão sem desafio SHALL
ser apresentada como tal, sem erro. (`RF-09-27`, `RF-09-28`)

A aplicação NEVER SHALL oferecer a declaração da **etiqueta ODS no desafio**: ela é herdada da
missão, ou da trilha na falta dela, e o núcleo recusa desafio que a declare. (`RN-09-36`)

#### Scenario: A trilha em rascunho mostra o desafio declarado

- **WHEN** o Mestre abre uma trilha em rascunho em que já declarou um desafio de coleta
- **THEN** a aplicação apresenta o desafio na missão a que ele pertence

#### Scenario: Missão sem desafio é apresentada como tal

- **WHEN** o Mestre abre uma missão que ainda não tem desafio de coleta
- **THEN** a aplicação apresenta que não há desafio declarado, e oferece declarar um

#### Scenario: O formulário do desafio não declara etiqueta ODS

- **WHEN** o Mestre abre a declaração do desafio de coleta
- **THEN** nenhum campo de etiqueta ODS é apresentado, porque a etiqueta é herdada

### Requirement: O Mestre avalia a solicitação de novo local dos desafios das suas trilhas

A App 09 SHALL apresentar ao Mestre as **solicitações de novo local em aberto** dos desafios das
**suas** trilhas, cada uma com o nível pretendido, o rótulo, a justificativa e o desafio de
origem, e SHALL oferecer **aprovar** ou **recusar** cada uma. A aprovação SHALL exigir o **local
pai** dentro da hierarquia da comunidade da solicitação; a recusa SHALL exigir o **motivo**, sem
o qual a aplicação NEVER SHALL enviá-la. (`RF-09-53`)

A aplicação NEVER SHALL apresentar solicitação de desafio de trilha de outro Mestre — o recorte
é do núcleo, e a tela não o alarga —, e NEVER SHALL oferecer o **cadastro direto de local** nem
a criação de Comunidade Virtual, que seguem privativos de Admin (PRD-09 §3.2). A solicitação já
avaliada SHALL sair da lista.

Recusada a avaliação pelo núcleo — hierarquia inválida, recusa sem motivo ou solicitação já
avaliada —, a aplicação SHALL apresentar o que está errado em linguagem simples, e a solicitação
SHALL continuar em aberto na tela. (`RN-09-16`)

#### Scenario: O Mestre aprova a solicitação informando o local pai

- **WHEN** o Mestre aprova uma solicitação de novo local escolhendo o local pai na hierarquia da
  comunidade
- **THEN** a aplicação apresenta a solicitação como aprovada e ela sai da lista das em aberto

#### Scenario: A recusa exige o motivo antes de enviar

- **WHEN** o Mestre recusa uma solicitação sem escrever o motivo
- **THEN** a aplicação não envia a recusa e pede o motivo

#### Scenario: A tela não alcança solicitação de trilha alheia

- **WHEN** há solicitações de desafios de trilhas de outro Mestre na mesma comunidade
- **THEN** a aplicação não as apresenta

#### Scenario: A App 09 não cadastra local nem comunidade

- **WHEN** o Mestre abre a área de território
- **THEN** nenhuma ação de cadastrar local diretamente ou de criar Comunidade Virtual é oferecida

#### Scenario: A hierarquia inválida vira mensagem simples

- **WHEN** o Mestre aprova informando local pai de nível que não é o imediatamente acima e o
  núcleo recusa
- **THEN** a aplicação apresenta em linguagem simples que o local pai precisa ser do nível acima,
  e a solicitação continua em aberto

### Requirement: A App 09 alerta enquanto houver solicitação de local sem desfecho

A App 09 SHALL apresentar **alerta** enquanto houver ao menos uma solicitação de novo local dos
desafios das trilhas do Mestre **sem desfecho**, visível fora da área de território, para que ele
não precise entrar nela para saber que há pedido parado. O alerta SHALL desaparecer quando a
última solicitação em aberto for aprovada ou recusada. (`RF-09-54`)

O alerta SHALL alcançar **todas as comunidades** em que há solicitação em aberto das trilhas do
Mestre, e NEVER SHALL depender de o Mestre escolher uma comunidade antes: a trilha é bem comum da
plataforma e alcança todas elas. (`RN-01-42`)

#### Scenario: O alerta aparece enquanto há pedido parado

- **WHEN** existe solicitação de novo local em aberto num desafio de trilha do Mestre
- **THEN** a aplicação apresenta o alerta fora da área de território

#### Scenario: O alerta some quando a última é tratada

- **WHEN** o Mestre trata a última solicitação em aberto
- **THEN** o alerta deixa de ser apresentado

#### Scenario: O alerta não depende de escolher comunidade

- **WHEN** o Mestre entra na aplicação e há solicitação em aberto em comunidade que ele não
  selecionou
- **THEN** o alerta é apresentado assim mesmo

#### Scenario: Solicitação de trilha alheia não gera alerta

- **WHEN** a única solicitação em aberto é de um desafio de trilha de outro Mestre
- **THEN** nenhum alerta é apresentado ao Mestre

### Requirement: O Mestre registra a proposta de evolução e acompanha o status

A App 09 SHALL oferecer ao Mestre o registro de **proposta de evolução da plataforma**, em
**texto**, na fila única da gestão, e SHALL apresentar as propostas que ele registrou com a
**situação**, o **prazo** e, concluídas, o **desfecho** — e, na não adotada, o **motivo do
retorno em linguagem simples**. (`RF-09-55`)

A aplicação NEVER SHALL oferecer envio de **áudio**, e NEVER SHALL apresentar proposta de outra
persona. O retorno SHALL ser lido **dentro da aplicação**: nenhuma notificação por e-mail é
construída. (`RN-09-23`)

A aplicação NEVER SHALL oferecer ao Mestre avaliar proposta alguma, a sua inclusive — a avaliação
é ato de Admin, na App 03 (PRD-09 §3.2).

#### Scenario: O Mestre registra a proposta em texto

- **WHEN** o Mestre escreve uma proposta de evolução da plataforma e a envia
- **THEN** a aplicação apresenta a proposta registrada, com a situação recebida e o prazo

#### Scenario: A aplicação não oferece áudio

- **WHEN** o Mestre abre o registro da proposta
- **THEN** nenhum campo ou botão de gravação de áudio é apresentado

#### Scenario: O Mestre acompanha o desfecho na própria aplicação

- **WHEN** uma proposta do Mestre é concluída como não adotada
- **THEN** a aplicação apresenta a situação e o motivo do retorno em linguagem simples, sem que
  nenhum e-mail seja enviado

#### Scenario: A lista não mostra proposta de outra persona

- **WHEN** há propostas de outros Mestres e de Guerreiros e Guerreiras na fila única
- **THEN** a aplicação apresenta apenas as do Mestre em sessão

#### Scenario: A avaliação não é oferecida ao Mestre

- **WHEN** o Mestre abre uma proposta que registrou
- **THEN** nenhuma ação de adotar ou não adotar é apresentada

### Requirement: A App 09 apresenta ao Mestre as necessidades de recurso das aulas dele

A App 09 SHALL apresentar ao Mestre a lista das **necessidades de recurso** das aulas das
comunidades a que ele está vinculado, cada uma com o **tipo de recurso**, a **quantidade que
falta**, o **valor em moedas**, o **ponto de apoio** e a **data e o horário da aula**
(`RF-09-56`). A falta é o que impede a atividade de acontecer: a necessidade existe justamente
para a falta virar pedido, e não recusa silenciosa (`RN-09-12`).

A lista SHALL vir **derivada do núcleo**: a aplicação NEVER SHALL somar, reordenar por saldo nem
recalcular a falta, e NEVER SHALL apresentar necessidade de aula de comunidade a que o Mestre
não está vinculado — o recorte é do núcleo, e a tela não o alarga.

A aplicação NEVER SHALL apresentar valor **em reais** nesta lista, nem dado de pessoa: a
necessidade descreve recurso, aula e lugar. Necessidade cujo tipo de recurso esteja **sem valor
de referência vigente** SHALL continuar aparecendo, com a quantidade que falta e declarando que
não há valor de referência vigente, e a aplicação NEVER SHALL arbitrar valor nem nome no lugar
do que o núcleo não serviu.

#### Scenario: O Mestre vê a falta das aulas da comunidade dele

- **WHEN** o Mestre abre a área de recursos e há aula pendente de lastro na comunidade dele
- **THEN** a aplicação apresenta a necessidade com o tipo de recurso, a quantidade que falta, o
  valor em moedas, o ponto de apoio e a data e o horário da aula

#### Scenario: A lista não traz reais

- **WHEN** as necessidades são apresentadas
- **THEN** nenhum valor em reais aparece na lista

#### Scenario: A necessidade sem valor de referência vigente continua na lista

- **WHEN** o tipo de recurso em falta não tem valor de referência vigente
- **THEN** a aplicação apresenta a necessidade com a quantidade que falta e declara que não há
  valor de referência vigente, sem arbitrar um

#### Scenario: Sem necessidade em aberto a lista diz isso

- **WHEN** não há aula pendente de lastro na comunidade do Mestre
- **THEN** a aplicação declara que não há necessidade de recurso em aberto

### Requirement: O Mestre assume a necessidade como absorção em um ato de confirmação

A App 09 SHALL oferecer, **a partir da própria necessidade**, assumir o recurso como **aporte
por absorção**, em um **ato de confirmação** — um passo só, sem homologação de Admin
(`RF-09-57`). A absorção SHALL declarar a **aula** cuja necessidade atende, e o tipo de recurso
e o ponto de apoio SHALL ser os da necessidade de origem, nunca escolhidos à parte.

A aplicação SHALL apresentar que o aporte nasce **em nome do próprio Mestre** e **marcado como
ressarcível**, e que a aula é confirmada assim que o saldo fechar, sem intervenção de Admin
(`RF-09-58`, `RN-09-13`). Ela NEVER SHALL oferecer registrar aporte em nome de outra persona,
homologar aporte algum, nem declarar a destinação — a absorção não a escolhe.

O formulário SHALL exigir o **valor de origem em reais** quando o tipo de recurso for de
natureza **consumível, durável ou financeira**, porque houve desembolso e é esse valor que o
ressarcimento devolve, e NEVER SHALL exigi-lo na natureza **serviço**. Onde o valor em reais for
pedido, a aplicação SHALL apresentá-lo **ao lado do equivalente em moedas**. O formulário SHALL
exigir o **comprovante** quando o tipo de recurso o exigir, e NEVER SHALL aceitar arquivo que não
seja PDF, JPG ou PNG.

Quantidade **menor que a falta** SHALL ser aceita: ela credita, a necessidade reaparece com a
falta abatida e a aula segue pendente de lastro. Fechado o saldo, a necessidade SHALL sair da
lista e a aula SHALL aparecer confirmada.

Recusado o registro pelo núcleo — valor de origem em falta, comprovante exigido e ausente, tipo
que a aula não consome ou tipo sem vigência que cubra a data —, a aplicação SHALL apresentar o
que está errado em **linguagem simples**, e a necessidade SHALL continuar na lista (`RN-09-16`).

#### Scenario: O Mestre absorve a necessidade em um ato

- **WHEN** o Mestre assume uma necessidade, informa a quantidade e o valor de origem em reais e
  confirma
- **THEN** a aplicação registra o aporte em nome dele, apresenta-o como ressarcível e recarrega
  a lista de necessidades

#### Scenario: A absorção parcial abate a falta e a aula segue pendente

- **WHEN** o Mestre absorve quantidade menor do que a falta
- **THEN** a aplicação apresenta a mesma necessidade com a falta abatida

#### Scenario: A absorção que fecha o saldo tira a necessidade da lista

- **WHEN** o Mestre absorve exatamente o que faltava à aula
- **THEN** a necessidade deixa de ser apresentada e a aula aparece confirmada

#### Scenario: O valor de origem é exigido onde houve desembolso

- **WHEN** o Mestre assume uma necessidade de tipo de natureza consumível
- **THEN** a aplicação pede o valor de origem em reais, ao lado do equivalente em moedas, e não
  envia o registro sem ele

#### Scenario: A absorção de serviço não pede reais

- **WHEN** o Mestre assume uma necessidade de tipo de natureza serviço
- **THEN** nenhum campo de valor em reais é apresentado, e o registro é enviado sem ele

#### Scenario: A aplicação não oferece homologação nem provedor alheio

- **WHEN** o Mestre abre o ato de absorção
- **THEN** nenhum campo de provedor, de homologação ou de destinação é apresentado

#### Scenario: A recusa do núcleo vira mensagem simples

- **WHEN** o núcleo recusa o registro porque o tipo de recurso não tem vigência que cubra a data
  do aporte
- **THEN** a aplicação apresenta o motivo em linguagem simples e a necessidade continua na lista

### Requirement: O Mestre acompanha a situação do ressarcimento do que absorveu

A App 09 SHALL apresentar ao Mestre as absorções **dele mesmo**, cada uma com o **tipo de
recurso**, a **quantidade**, o **ponto de apoio**, o **valor em moedas**, a **data** e a
**situação de ressarcimento** — em aberto, ressarcido ou não se aplica (`RF-09-59`).

A leitura SHALL ser **somente leitura**: a aplicação NEVER SHALL oferecer exigir, apressar,
reordenar ou cancelar ressarcimento, e NEVER SHALL apresentar absorção de outra persona.

A aplicação SHALL apresentar a situação **não se aplica** como o que ela é — absorção de
serviço, em que quem absorve dá tempo e não há desembolso a devolver — e NEVER SHALL apresentá-la
como pendência.

#### Scenario: O Mestre vê o que absorveu e a situação de cada aporte

- **WHEN** o Mestre abre o acompanhamento e absorveu recursos antes
- **THEN** a aplicação apresenta cada aporte com tipo, quantidade, ponto de apoio, moedas, data e
  a situação de ressarcimento

#### Scenario: A tela não oferece apressar o ressarcimento

- **WHEN** o Mestre abre um aporte com ressarcimento em aberto
- **THEN** nenhuma ação de exigir, apressar, reordenar ou cancelar é apresentada

#### Scenario: A absorção de outro Mestre não aparece

- **WHEN** há absorções em aberto de outro Mestre
- **THEN** elas não são apresentadas

#### Scenario: A absorção de serviço não aparece como pendência

- **WHEN** o Mestre absorveu um serviço
- **THEN** a aplicação apresenta a situação como não se aplica, e não como ressarcimento em
  aberto

### Requirement: A App 09 não coleta nem exibe dado bancário

A App 09 NEVER SHALL apresentar campo que colete **chave PIX, banco ou conta**, e NEVER SHALL
exibir dado bancário de ninguém: a plataforma não o guarda, e do trâmite ela retém apenas o
**comprovante da transferência**, anexado pelo Admin ao registrar o ressarcimento (`RF-09-60`).

Onde o Mestre acompanha o que absorveu, a aplicação SHALL declarar que o ressarcimento ocorre
havendo receita destinada a ele e que, nessa etapa, a **chave PIX é enviada por e-mail ao
Admin** — o único retorno por e-mail do Ciclo 01, e ato da pessoa, fora da plataforma. A
aplicação NEVER SHALL enviar e-mail, nem construir notificação por e-mail (`RN-09-23`).

#### Scenario: Nenhum campo pede dado bancário

- **WHEN** o Mestre percorre a área de recursos, do ato de absorção ao acompanhamento
- **THEN** nenhum campo de chave PIX, banco ou conta é apresentado

#### Scenario: A tela orienta o envio da chave por e-mail ao Admin

- **WHEN** o Mestre abre o acompanhamento do que absorveu
- **THEN** a aplicação declara que a plataforma não guarda dado bancário e que a chave PIX é
  enviada por e-mail ao Admin quando houver receita destinada

#### Scenario: A aplicação não envia e-mail

- **WHEN** um aporte do Mestre passa a ressarcido
- **THEN** a situação é lida dentro da aplicação, sem que nenhum e-mail seja enviado por ela

### Requirement: O Mestre cadastra o responsável que se apresentou no encontro

A App 09 SHALL oferecer ao Mestre em sessão o cadastro da persona de **responsável**, com o
**nome** dela. A tela SHALL declarar que o cadastro pressupõe que o responsável **se apresentou
pessoalmente**, e a aplicação NEVER SHALL oferecer caminho de cadastro à distância — solicitação,
convite ou autocadastro do responsável. A tela NEVER SHALL exigir e-mail, documento ou
digitalização do termo: documento e termo são atos da gestão, na App 03. O **e-mail** SHALL ser
oferecido como campo **opcional**, declarado como o da conta Google com que o responsável
entrará na App 07; e-mail já usado por outra pessoa SHALL ser recusado em linguagem simples, no
campo. (`RF-09-147`, `RF-01-92`, decisão do fundador de 2026-11-27) O responsável SHALL ser a **única**
persona que a App 09 cadastra. (`RF-09-62`, `RN-09-15`, invariante 3 do documento 99 §6)

#### Scenario: O Mestre cadastra o responsável

- **WHEN** o Mestre informa o nome do responsável apresentado no encontro e confirma
- **THEN** a aplicação cadastra a persona de responsável e segue para o vínculo

#### Scenario: O Mestre cadastra o responsável com o e-mail da conta Google

- **WHEN** o Mestre informa nome e e-mail do responsável e confirma
- **THEN** o responsável passa a existir com o e-mail, e pode entrar na App 07 pela conta
  Google desse e-mail

#### Scenario: O e-mail não é exigido

- **WHEN** o Mestre confirma o cadastro só com o nome
- **THEN** o responsável é cadastrado sem e-mail, e o cadastro segue para o vínculo

#### Scenario: A tela declara a apresentação presencial

- **WHEN** o Mestre abre o cadastro de responsável
- **THEN** a tela declara que o cadastro pressupõe a apresentação pessoal do responsável

#### Scenario: Cadastro sem nome é recusado em linguagem simples

- **WHEN** o Mestre confirma o cadastro sem informar o nome
- **THEN** a aplicação aponta o campo em falta, em linguagem simples, e nada é cadastrado

#### Scenario: A App 09 não cadastra outra persona

- **WHEN** o Mestre percorre a área de responsáveis
- **THEN** não lhe é oferecido cadastrar Guerreiro(a), Mestre, Apoiador nem Admin

### Requirement: O Mestre vincula os Guerreiros e Guerreiras declarando o parentesco

A App 09 SHALL permitir que o Mestre vincule ao responsável recém-cadastrado os Guerreiros e
Guerreiras **já ativos** que ele pode alcançar, escolhidos numa lista servida pelo núcleo e
apresentada por **nick e avatar**. Cada vínculo SHALL exigir o **grau de parentesco em texto
livre**, e o grau SHALL ser declarado **por vínculo**, ainda que o mesmo responsável seja
vinculado a mais de uma criança. A aplicação NEVER SHALL exibir imagem real de Guerreiro(a) nem
oferecer caminho para criar a persona da criança a partir daqui. (`RF-09-62`, `RF-09-63`,
`RN-09-18`, invariante 12 do documento 99 §6)

Cada vínculo já criado que a aplicação apresenta SHALL identificar o **Guerreiro(a) pelo
nick**, ao lado do grau de parentesco. O parentesco sozinho NEVER SHALL bastar: ele se repete
entre irmãos, e o Mestre precisa conferir a quem cada vínculo se refere. O Guerreiro(a) sem
nick gravado SHALL ser apresentado de modo que a linha continue distinguível. (`RF-09-63`)

#### Scenario: O vínculo é criado com o grau declarado

- **WHEN** o Mestre escolhe um Guerreiro(a) da lista e informa o grau de parentesco
- **THEN** a aplicação cria o vínculo com aquele grau e o apresenta entre os já criados

#### Scenario: O vínculo apresentado identifica o Guerreiro(a) pelo nick

- **WHEN** o Mestre vincula um Guerreiro(a) e o vínculo é criado
- **THEN** a linha do vínculo apresenta o nick daquele Guerreiro(a) junto do grau declarado

#### Scenario: Dois vínculos de mesmo parentesco continuam distinguíveis

- **WHEN** o Mestre vincula o mesmo responsável a dois Guerreiros e Guerreiras, os dois com
  o parentesco "Pai"
- **THEN** as duas linhas se distinguem pelo nick de cada Guerreiro(a), e não aparecem como
  duas linhas iguais

#### Scenario: Guerreiro(a) sem nick gravado não apaga a linha

- **WHEN** o vínculo criado alcança um Guerreiro(a) que ainda não tem nick gravado
- **THEN** a linha permanece visível e sinaliza a ausência do nick, sem sumir nem ficar
  reduzida ao parentesco sozinho

#### Scenario: Cada vínculo tem o seu grau

- **WHEN** o Mestre vincula o mesmo responsável a dois Guerreiros e Guerreiras
- **THEN** cada vínculo pede e guarda o seu grau, sem que um herde o do outro

#### Scenario: Vínculo sem grau de parentesco é recusado

- **WHEN** o Mestre tenta vincular sem informar o grau de parentesco
- **THEN** a aplicação aponta o campo em falta e nenhum vínculo é criado

#### Scenario: A escolha do Guerreiro(a) é por nick e avatar

- **WHEN** o Mestre abre a lista de quem pode vincular
- **THEN** vê nick e avatar de cada Guerreiro(a), e nenhuma imagem real

### Requirement: O quarto vínculo é recusado em linguagem simples

A App 09 SHALL apresentar a recusa do **quarto** vínculo de responsável ao mesmo Guerreiro(a)
como o que é — o teto de três por criança —, em linguagem simples, sem código nem jargão. A
aplicação NEVER SHALL contar os vínculos por conta própria para bloquear a tela antes de tentar:
o teto é conferido pelo núcleo. Os três vínculos vigentes SHALL continuar válidos depois da
recusa, e o vínculo recusado NEVER SHALL desfazer o cadastro do responsável já criado.
(`RF-09-64`, `RN-09-15`, PRD-09 §12)

#### Scenario: O quarto vínculo é recusado com a razão dita

- **WHEN** o Mestre tenta vincular um responsável a um Guerreiro(a) que já tem três vínculos
  vigentes
- **THEN** a aplicação informa que a criança já tem o teto de três responsáveis, e o vínculo não
  é criado

#### Scenario: A recusa não perde o que já foi feito

- **WHEN** o quarto vínculo é recusado depois de o responsável já ter sido cadastrado
- **THEN** o responsável cadastrado permanece, os vínculos já criados permanecem, e o Mestre
  segue de onde estava

### Requirement: O Mestre cria a credencial provisória do responsável sem conta Google

A App 09 SHALL permitir que o Mestre crie, para o responsável que acabou de cadastrar, a
**credencial de usuário e senha provisória** destinada a quem não tem conta Google. A aplicação
SHALL exibir a senha provisória **uma única vez**, para entrega em mãos, SHALL avisar que ela não
volta a aparecer e NEVER SHALL oferecer caminho para recuperá-la ou reexibi-la. A aplicação NEVER
SHALL enviar a credencial por e-mail nem por mensageria. O caminho SHALL ser **opcional**: o
responsável com conta Google é cadastrado e vinculado sem credencial alguma. (`RF-09-65`,
`RN-09-23`, documento 03 §1.1)

#### Scenario: A senha provisória aparece uma vez

- **WHEN** o Mestre cria a credencial informando o usuário do responsável
- **THEN** a aplicação mostra a senha provisória com o aviso de que ela não aparece de novo

#### Scenario: A senha não se recupera

- **WHEN** o Mestre sai da tela depois de ver a senha provisória
- **THEN** não lhe é oferecido caminho algum para reexibir ou recuperar aquela senha

#### Scenario: O responsável com conta Google dispensa a credencial

- **WHEN** o Mestre conclui o cadastro e o vínculo sem criar credencial
- **THEN** a aplicação encerra o fluxo normalmente, sem exigir usuário nem senha

### Requirement: O Mestre publica a prova da própria habilidade

A App 09 SHALL oferecer ao Mestre em sessão a área do **próprio perfil**, onde ele publica
**currículo, portfólio, redes sociais e artefatos comprobatórios** da sua habilidade. Cada um
SHALL ser declarado como **endereço e rótulo** — link, nunca upload de arquivo —, e a aplicação
NEVER SHALL oferecer campo de anexo nesta área. A área SHALL apresentar os artefatos declarados
por Admin no cadastro dele em **leitura**, marcados como tais, e SHALL oferecer a remoção apenas
dos que o próprio Mestre publicou. (`RF-09-66`, `RN-02-01`, documento 02 §1)

#### Scenario: O Mestre publica o currículo

- **WHEN** o Mestre acrescenta ao perfil um artefato com endereço e rótulo
- **THEN** a aplicação o publica e ele passa a constar da prova de habilidade dele

#### Scenario: A área não aceita arquivo

- **WHEN** o Mestre abre a área do próprio perfil
- **THEN** só lhe são oferecidos os campos de endereço e rótulo, e nenhum campo de anexo

#### Scenario: O artefato do cadastro fica, marcado

- **WHEN** o perfil traz artefatos declarados por Admin no cadastro do Mestre
- **THEN** eles aparecem marcados como declarados no cadastro, sem caminho de remoção

#### Scenario: O Mestre remove o que ele mesmo publicou

- **WHEN** o Mestre remove um artefato que ele publicou
- **THEN** ele deixa de constar do perfil, e os demais permanecem

### Requirement: O Meu perfil apresenta e troca o nick e o avatar do próprio Mestre

A App 09 SHALL apresentar ao Mestre, na área do próprio perfil, o **nick** e o **avatar**
vigentes dele, e SHALL oferecer definir ou trocar cada um. A tela NEVER SHALL sugerir nick
algum, e NEVER SHALL condicionar o avatar a moeda acumulada — o piso é regra de marca do
Apoiador. Nick recusado por já estar em uso SHALL ser informado sem identificar de quem ele é.
(`RF-09-114`, `RN-01-30`, `RN-14-10`)

#### Scenario: O Mestre vê o que já tem antes de trocar

- **WHEN** o Mestre abre a área do próprio perfil
- **THEN** vê o nick e o avatar vigentes, ou a indicação de que ainda não os definiu

#### Scenario: O Mestre define o nick no primeiro acesso

- **WHEN** o Mestre ainda sem nick o escolhe e grava
- **THEN** o nick passa a ser o dele, e a tela não sugeriu nenhum

#### Scenario: Nick em uso é recusado sem denunciar ninguém

- **WHEN** o nick escolhido já pertence a outra persona
- **THEN** a tela diz que aquele nick está em uso e pede outro, sem dizer de quem é

### Requirement: O Meu perfil edita os artefatos do próprio Mestre

A App 09 SHALL oferecer ao Mestre alterar o **rótulo** e o **endereço** de cada artefato do
próprio perfil, o **declarado no cadastro** incluído — que continua **sem caminho de remoção** e
SHALL seguir marcado como declarado no cadastro. A tela SHALL continuar declarando que o
cadastro de Mestre é ato exclusivo de Admin e NEVER SHALL oferecer alteração de nome, e-mail ou
papel. (`RF-09-66`, `RF-09-67`, `RN-09-14`)

#### Scenario: O Mestre corrige um endereço errado

- **WHEN** o Mestre altera o endereço de um artefato do próprio perfil
- **THEN** o artefato passa a apontar para o novo endereço

#### Scenario: O do cadastro edita, mas não remove

- **WHEN** o Mestre abre um artefato declarado no cadastro
- **THEN** lhe é oferecido editá-lo e não lhe é oferecido removê-lo, e ele segue marcado como
  declarado no cadastro

#### Scenario: O perfil segue sem editar o cadastro

- **WHEN** o Mestre percorre a área do próprio perfil
- **THEN** não lhe é oferecido campo algum para alterar nome, e-mail ou papel

### Requirement: A App 09 não cadastra Mestre nem cria acesso de Mestre

A App 09 NEVER SHALL oferecer caminho para **cadastrar Mestre**, criar acesso de Mestre,
convidar outro Mestre ou alterar o papel de qualquer persona. A área do perfil SHALL declarar
que o cadastro de Mestre é ato exclusivo de Admin, com habilidade comprovada, e que a
aplicação alcança apenas a prova de habilidade e a identidade do próprio Mestre. A aplicação
NEVER SHALL oferecer ao Mestre a edição do próprio nome, e-mail ou papel. (`RF-09-67`,
`RN-09-14`, invariante 3 do documento 99 §6)

#### Scenario: Não há caminho para cadastrar Mestre

- **WHEN** o Mestre percorre todas as áreas da App 09
- **THEN** em nenhuma delas lhe é oferecido cadastrar Mestre ou criar acesso de Mestre

#### Scenario: O perfil declara de quem é o cadastro

- **WHEN** o Mestre abre a área do próprio perfil
- **THEN** lê que o cadastro de Mestre é exclusivo de Admin, com habilidade comprovada

#### Scenario: O Mestre não edita o próprio cadastro

- **WHEN** o Mestre percorre a área do próprio perfil
- **THEN** não lhe é oferecido campo algum para alterar nome, e-mail ou papel — a área alcança
  apenas os artefatos comprobatórios e a identidade (nick e avatar) do próprio Mestre

### Requirement: Toda tela da App 09 que grava dado pessoal avisa o que ali se coleta

A App 09 SHALL exibir um **aviso discreto** do que está sendo coletado em toda tela em que grava
dado pessoal — o cadastro do responsável e o vínculo; o perfil do próprio Mestre; o conteúdo
autoral da missão; a conferência de presença; o lançamento do desfecho da atividade; a
ocorrência de conduta; e a validação da criação original. Cada aviso SHALL nomear o dado
**daquela** tela, na linha correspondente da tabela do PRD-09 §11, e SHALL oferecer o acesso à
área detalhada de direitos. O aviso NEVER SHALL bloquear a tela, NEVER SHALL exigir confirmação
para continuar e NEVER SHALL impedir o envio do formulário. (`RF-09-68`, PRD-09 §11,
documento 03 §12)

#### Scenario: A tela de cadastro do responsável traz o aviso

- **WHEN** o Mestre abre o cadastro do responsável
- **THEN** um aviso discreto informa o que aquela tela coleta e dá acesso à área detalhada

#### Scenario: O aviso nomeia o dado daquela tela

- **WHEN** o Mestre abre a ocorrência de conduta ou o lançamento do desfecho da atividade
- **THEN** o aviso nomeia o dado daquela tela, e não o de outra

#### Scenario: O aviso não atrapalha o uso

- **WHEN** o aviso está exibido numa tela de cadastro, de lançamento ou de validação
- **THEN** o Mestre preenche e envia o formulário sem confirmar o aviso, e nada fica bloqueado

### Requirement: A App 09 abre a área Direitos e dados, em leitura

A App 09 SHALL oferecer a área **Direitos e dados**, alcançável pela navegação e por **todo**
aviso de coleta, que apresenta, para cada dado que o Mestre coleta, a **finalidade**, a **base
legal**, o **prazo de retenção** e **quem acessa**, conforme a tabela do PRD-09 §11. A área SHALL
declarar também que o Mestre **não vê imagem real de Guerreiro(a)** em tela alguma, que a criação
original só vai à vitrine com autorização do responsável, que a pontuação negativa fica restrita
à gestão e ao responsável daquele Guerreiro(a), e que o pedido de acesso, correção ou exclusão
chega pela App 07 e é tratado pela gestão. A área é de **leitura**: NEVER SHALL oferecer escrita,
exclusão ou exportação de dado. (`RF-09-68`, `RN-09-18`, `RN-09-19`, PRD-09 §11)

#### Scenario: A área apresenta o destino de cada dado

- **WHEN** o Mestre abre a área Direitos e dados
- **THEN** vê, para cada dado coletado, a finalidade, a base legal, o prazo de retenção e quem
  acessa

#### Scenario: O aviso leva à área

- **WHEN** o Mestre aciona o acesso à área detalhada a partir do aviso de uma tela que coleta
- **THEN** chega à área Direitos e dados

#### Scenario: A área é só de leitura

- **WHEN** o Mestre lê a área Direitos e dados
- **THEN** não lhe é oferecida escrita, exclusão nem exportação de dado, e o pedido de direitos
  é declarado como caminho da App 07

### Requirement: O Mestre declara a recompensa que o desbloqueio da missão libera

A App 09 SHALL permitir ao **Mestre autor** declarar, junto da missão, que o **desbloqueio** dela
libera **recompensa**, escolhendo o tipo de recurso e a **quantidade**, e SHALL apresentar a
recompensa declarada junto da missão na trilha. A tela SHALL dizer que a quantidade é **por
Guerreiro(a)** — o que cada um recebe na entrega —, e não o total da turma (decisão do fundador
de 2026-11-09, 02 §8.1).

A tela NEVER SHALL oferecer preço, saldo de pontos ou qualquer contrapartida do Guerreiro(a): a
recompensa de marco é conquistada, nunca comprada nem trocada. A aplicação NEVER SHALL exigir
lastro na declaração nem avisar que ele falta: a conferência acontece na entrega.
(`RF-09-84`, `RF-09-71`, `RF-09-72`, `RN-09-26`, `RN-09-27`, `RN-09-39`, invariante 23)

#### Scenario: O Mestre autor declara a recompensa do desbloqueio

- **WHEN** o Mestre autor declara que o desbloqueio de uma missão dele libera 1 unidade de um
  tipo de recurso
- **THEN** a aplicação grava a declaração e a apresenta junto da missão

#### Scenario: O campo diz que a quantidade é por Guerreiro(a)

- **WHEN** o Mestre autor abre a declaração de recompensa
- **THEN** o campo da quantidade diz que ela é por Guerreiro(a), e não o total da turma

#### Scenario: A tela não oferece preço nem troca

- **WHEN** o Mestre autor abre a declaração de recompensa
- **THEN** nenhum campo pede preço, pontos ou contrapartida do Guerreiro(a)

#### Scenario: A declaração não exige lastro

- **WHEN** o Mestre autor declara recompensa de um tipo sem saldo em ponto de apoio algum
- **THEN** a aplicação grava a declaração normalmente, sem aviso de falta de lastro

### Requirement: A App 09 apresenta ao Mestre as entregas de recompensa pendentes

A App 09 SHALL apresentar ao Mestre, em **Minhas turmas**, a fila das **entregas pendentes**: os
Guerreiros e Guerreiras da comunidade dele que alcançaram marco com recompensa declarada e ainda
não a receberam, com a trilha, o marco, o tipo de recurso e a quantidade. Confirmada a entrega
pelo Mestre, a pendência SHALL sair da fila.

Cada Guerreiro(a) SHALL aparecer por **nick e avatar**, e nenhuma imagem real SHALL ser exibida.
A fila NEVER SHALL exibir valor em moedas nem em reais. Recusada a entrega pelo núcleo, a
aplicação SHALL dizer em linguagem simples qual foi o motivo — como a falta de lastro ou o marco
não alcançado —, sem código de erro. A fila NEVER SHALL marcar uma pendência como esgotada pelas
entregas feitas a outros Guerreiros e Guerreiras (decisão do fundador de 2026-11-09). (`RF-09-75`, `RF-09-76`, `RN-09-18`,
invariantes 12 e 16, PRD-09 §12)

#### Scenario: A fila mostra quem conquistou e ainda não recebeu

- **WHEN** um Guerreiro(a) da comunidade do Mestre desbloqueia missão com recompensa declarada
- **THEN** a aplicação passa a apresentá-lo na fila de entregas pendentes, com a trilha, o marco,
  o tipo de recurso e a quantidade

#### Scenario: A fila não marca pendência como esgotada

- **WHEN** o Mestre já entregou a recompensa a um Guerreiro(a) e outros alcançaram o mesmo marco
- **THEN** a pendência dos outros aparece sem marca de esgotada, pronta para a entrega

#### Scenario: A entrega confirmada sai da fila

- **WHEN** o Mestre confirma a entrega pela aplicação
- **THEN** a pendência deixa de aparecer na fila

#### Scenario: A recusa da entrega é traduzida

- **WHEN** o núcleo recusa a entrega por falta de lastro no ponto de apoio
- **THEN** a aplicação diz em linguagem simples que falta o recurso naquele ponto de apoio, sem
  código de erro

#### Scenario: A fila não exibe imagem real nem custo

- **WHEN** a aplicação apresenta a fila de entregas pendentes
- **THEN** cada Guerreiro(a) aparece por nick e avatar, e nenhum campo traz valor em moedas ou
  em reais

### Requirement: O Mestre duplica uma trilha pela lista de trilhas

A App 09 SHALL permitir ao Mestre **duplicar** uma trilha a partir da lista de trilhas, criando
uma trilha nova **em rascunho** sob a autoria dele, e SHALL levá-lo à trilha nova logo em
seguida, para que ele a edite.

A aplicação SHALL deixar claro, antes de duplicar, que a cópia nasce em **rascunho**, que ela
traz as missões e as atividades da origem e que **não** traz o percurso de Guerreiro(a) algum. A
trilha de origem NEVER SHALL ser apresentada como alterada pela duplicação. (`RF-09-13`,
`RF-09-04`, `RN-09-05`)

#### Scenario: O Mestre duplica e cai na trilha nova

- **WHEN** o Mestre pede a duplicação de uma trilha publicada
- **THEN** a aplicação cria a cópia em rascunho sob a autoria dele e o leva à trilha nova

#### Scenario: A aplicação diz o que a cópia traz e o que não traz

- **WHEN** o Mestre pede a duplicação
- **THEN** a aplicação avisa, antes de duplicar, que a cópia nasce em rascunho, traz missões e
  atividades e não traz percurso de Guerreiro(a) algum

#### Scenario: A trilha de origem segue como estava

- **WHEN** a duplicação termina
- **THEN** a trilha de origem continua na lista com a mesma situação e o mesmo autor

### Requirement: O Mestre cadastra e troca o próprio PIN de confirmação na App 09

A App 09 SHALL oferecer ao **Mestre** em sessão, na área do perfil, uma tela para cadastrar ou
trocar o **próprio** PIN de confirmação, de 4 dígitos, digitado duas vezes e mascarado. A tela
SHALL dizer se o Mestre já tem PIN cadastrado — sem mostrá-lo — e para que ele serve: confirmar
a identidade de um Guerreiro(a) no App 01. PIN fora do formato ou com as duas digitações
diferentes SHALL ser recusado na própria tela, antes do envio. (`RF-09-121`, `RF-01-75`)

#### Scenario: O Mestre cadastra o PIN

- **WHEN** um Mestre digita duas vezes o mesmo PIN de 4 dígitos e confirma
- **THEN** a aplicação envia o PIN ao núcleo e diz que ele está cadastrado, sem mostrá-lo

#### Scenario: PIN fora do formato não sai da tela

- **WHEN** o Mestre digita três dígitos ou uma letra
- **THEN** a aplicação não envia nada e diz que o PIN tem 4 dígitos

#### Scenario: A tela diz se já há PIN

- **WHEN** um Mestre que já cadastrou o PIN abre a tela
- **THEN** a tela diz que há PIN cadastrado e oferece a troca, sem exibir o PIN

### Requirement: O Mestre consulta os responsáveis que alcança e retoma o vínculo de um deles

A App 09 SHALL abrir a área **Responsáveis** apresentando os responsáveis que o núcleo serve
ao Mestre em sessão, cada um com o **nome** e com os Guerreiros e Guerreiras vinculados por
**nick**, **nome** e **grau de parentesco**. Vinculado sem nick ou sem nome SHALL ter a
ausência sinalizada, sem sumir da linha. A aplicação NEVER SHALL recortar a lista por conta
própria: o alcance do Mestre — as comunidades em que atua somadas aos responsáveis que ele
próprio cadastrou — é do núcleo. (`RF-09-122`, `RF-09-62`, decisão de exibição do fundador de
2026-11-26)

Responsável **sem vínculo** SHALL aparecer sinalizado como tal. É o cadastro interrompido no
encontro, e é o caso que mais alcança o Mestre, que cadastra presencialmente. (`RF-09-122`)

O **cadastro** de responsável SHALL continuar disponível, alcançável a partir da lista, e
NEVER SHALL ser o que a área apresenta primeiro. A aplicação SHALL oferecer, a partir de um
responsável da lista, **vincular outro Guerreiro(a)** a ele declarando o grau de parentesco,
sem exigir novo cadastro; o teto de três SHALL continuar explicado quando o núcleo o recusar.
(`RF-09-122`, `RF-09-62`, `RF-09-63`, `RN-09-15`)

Cada linha SHALL apresentar o **acesso** do responsável: o e-mail do login social e o usuário
da credencial de usuário e senha, quando existem, e a indicação de **sem acesso** quando nenhum
dos dois existe. A lista NEVER SHALL apresentar senha, nem imagem real, nascimento ou contato
do Guerreiro(a). A App 09 NEVER SHALL oferecer a edição da ficha, que é do Admin.
(`RF-09-122`, `RF-01-92`, decisão do fundador de 2026-11-27) A área SHALL exibir o aviso de coleta
que toda tela de dado pessoal da App 09 já exibe. (`RF-09-122`, `RN-09-18`, invariante 12 do
documento 99 §6)

#### Scenario: A área abre na lista dos responsáveis que o Mestre alcança

- **WHEN** o Mestre abre a área Responsáveis
- **THEN** vê os responsáveis que o núcleo lhe serve, cada um com o nome e os vinculados por
  nick, nome e grau de parentesco, e não é levado direto ao cadastro

#### Scenario: Cadastro interrompido no encontro aparece sinalizado

- **WHEN** o Mestre cadastrou um responsável e saiu antes de criar qualquer vínculo
- **THEN** aquele responsável aparece na lista, marcado como sem Guerreiro(a) vinculado

#### Scenario: O cadastro continua alcançável a partir da lista

- **WHEN** o Mestre precisa cadastrar um responsável novo
- **THEN** alcança o cadastro a partir da lista, e ao concluir volta à lista com o que criou

#### Scenario: O Mestre retoma um responsável e vincula outro Guerreiro(a)

- **WHEN** o Mestre escolhe um responsável da lista e vincula um Guerreiro(a) declarando o grau
  de parentesco
- **THEN** o vínculo é criado para aquele responsável, e nenhum responsável novo é cadastrado

#### Scenario: O teto de três continua explicado na retomada

- **WHEN** o Mestre retoma um responsável e tenta vinculá-lo a um Guerreiro(a) que já tem três
  responsáveis vigentes
- **THEN** a aplicação explica o teto de três e o vínculo não é criado

#### Scenario: Lista vazia é dita, não some

- **WHEN** o Mestre não alcança responsável algum
- **THEN** a área diz que não há responsável e continua oferecendo cadastrar um

#### Scenario: A linha mostra como o responsável entra

- **WHEN** o Mestre lê a lista e um responsável tem e-mail e usuário de acesso
- **THEN** a linha dele apresenta o e-mail e o usuário

#### Scenario: Responsável sem acesso é sinalizado

- **WHEN** um responsável não tem e-mail nem usuário de acesso
- **THEN** a linha dele o marca como sem acesso

#### Scenario: A lista não expõe credencial nem dado civil da criança

- **WHEN** o Mestre lê a lista
- **THEN** nenhuma linha traz senha, nem imagem real, nascimento ou contato de Guerreiro(a), e
  não há ação de editar a ficha

### Requirement: O bloco Conteúdo identifica cada conteúdo que lista

A App 09 SHALL apresentar, para cada conteúdo da missão, um **rótulo** que o distinga dos
demais, e NEVER SHALL identificar um conteúdo apenas pelo valor do tipo, que repete entre
conteúdos diferentes e não permite escolher qual corrigir. A autoria SHALL aparecer em todo
conteúdo, e a fonte em todo conteúdo de terceiro. (`RF-09-125`, `RF-09-24`,
PRD-09 §§6.3, 10)

#### Scenario: Três conteúdos de texto se distinguem na lista

- **WHEN** a missão tem três conteúdos de texto e o Mestre autor abre o bloco Conteúdo
- **THEN** cada um traz as primeiras palavras do próprio corpo, e nenhuma linha diz apenas
  "texto"

#### Scenario: O conteúdo com arquivo é identificado pelo tipo e pelo tamanho

- **WHEN** a missão tem um conteúdo de imagem com o envio confirmado
- **THEN** a linha dele traz o tipo em palavras e o tamanho do arquivo — o núcleo guarda a
  referência, nunca o nome do arquivo —, e a do conteúdo sem envio confirmado diz que o envio
  está pendente

#### Scenario: O link é identificado pelo domínio

- **WHEN** a missão tem um conteúdo de link externo
- **THEN** a linha dele traz o domínio do endereço

#### Scenario: A fonte do terceiro aparece na linha

- **WHEN** um dos conteúdos da missão é declarado de terceiro
- **THEN** a linha dele traz a fonte declarada

### Requirement: O bloco Conteúdo exibe o conteúdo, e o arquivo só quando o Mestre pede

A App 09 SHALL **exibir** no bloco Conteúdo cada conteúdo já gravado: o texto e o link externo
de imediato, e a imagem, o vídeo e o arquivo de apoio **sob demanda**, por comando do Mestre
autor. A aplicação NEVER SHALL buscar os bytes de conteúdo algum antes desse comando. A mídia
exibida SHALL usar a moldura de tamanho fixo que a App 09 já aplica, e o conteúdo sem envio
confirmado SHALL ser dito **pendente**. (`RF-09-125`, `RN-09-46`, PRD-09 §§6.3, 10)

#### Scenario: O texto aparece sem pedir nada

- **WHEN** o Mestre autor abre o bloco Conteúdo de uma missão com conteúdo de texto
- **THEN** o texto é exibido, e nenhuma requisição de arquivo é feita

#### Scenario: Abrir a tela não busca arquivo algum

- **WHEN** o Mestre autor abre a trilha numa etapa cujas missões têm vídeo e imagem gravados
- **THEN** nenhuma requisição dos bytes desses arquivos é feita até ele pedir a exibição

#### Scenario: A imagem é exibida quando o Mestre pede

- **WHEN** o Mestre autor comanda a exibição de um conteúdo de imagem
- **THEN** a aplicação busca os bytes e os exibe na moldura de tamanho fixo

#### Scenario: Conteúdo sem envio confirmado é dito pendente

- **WHEN** o Mestre autor comanda a exibição de um conteúdo cujo envio nunca foi confirmado
- **THEN** a aplicação diz que o envio está pendente, e nada aparece quebrado

### Requirement: O bloco Conteúdo corrige, remove e move cada conteúdo

A App 09 SHALL oferecer, em cada conteúdo listado, o caminho de **corrigi-lo** — corpo,
endereço, autoria e fonte —, de **removê-lo** e de **movê-lo** para cima ou para baixo. A
correção SHALL reaproveitar a tela da escrita, com o rascunho automático guardado **por
conteúdo**. A aplicação NEVER SHALL oferecer a troca do tipo nem a do arquivo.
(`RF-09-123`, `RF-09-124`, `RF-09-126`, `RN-09-45`, `RN-09-16`, PRD-09 §§6.3, 10)

#### Scenario: O Mestre corrige o texto já gravado

- **WHEN** o Mestre autor comanda a correção de um conteúdo de texto e confirma o corpo novo
- **THEN** a aplicação grava a correção e passa a apresentar o corpo corrigido na lista

#### Scenario: O rascunho de uma edição não invade outra

- **WHEN** o Mestre autor começa a corrigir um conteúdo, sai sem confirmar e abre a correção de
  outro conteúdo da mesma missão
- **THEN** cada um retoma o próprio rascunho, e nenhum texto aparece no conteúdo errado

#### Scenario: O Mestre remove um conteúdo

- **WHEN** o Mestre autor comanda a remoção de um conteúdo
- **THEN** a aplicação o remove pelo núcleo e deixa de apresentá-lo na lista

#### Scenario: O Mestre move um conteúdo na lista

- **WHEN** o Mestre autor comanda subir um conteúdo que está em segundo lugar
- **THEN** a lista passa a apresentá-lo em primeiro, na ordem que o núcleo gravou

#### Scenario: Trocar o tipo é dito, não oferecido

- **WHEN** o Mestre autor abre a correção de um conteúdo de vídeo
- **THEN** a tela não oferece trocar o tipo nem o arquivo, e diz que para isso o caminho é
  remover e cadastrar outro

#### Scenario: A recusa do núcleo chega com o motivo

- **WHEN** a correção é recusada por deixar vazio o corpo de um conteúdo de texto
- **THEN** a tela apresenta o motivo que o núcleo declarou, e não uma falha genérica

### Requirement: O bloco Atividades corrige cada atividade

A App 09 SHALL permitir ao Mestre autor corrigir, a partir da lista, **título**, **descrição**,
**modalidade**, **formato** e **produção esperada** de uma atividade já criada, pelo mesmo
formulário da criação, com os valores gravados já preenchidos. A **natureza** NEVER SHALL ser
oferecida na correção, e a **aula** do encontro NEVER SHALL ser campo dela; a aplicação SHALL
avisar, ao levar o formato para fora do presencial, que a aula declarada deixa de valer
(`RN-09-48`, `RN-09-49`). A correção SHALL valer em qualquer situação da trilha, publicada
inclusive, e a aplicação SHALL marcar o instante da gravação como já faz nos demais blocos da
missão. (`RF-09-127`, `RN-09-48`, `RN-09-49`, PRD-09 §§6.1, 7)

#### Scenario: O Mestre corrige o título da atividade

- **WHEN** o Mestre autor escolhe corrigir uma atividade da lista e grava outro título
- **THEN** a aplicação grava a correção no núcleo, a linha passa a exibir o título novo e a marca
  de gravação aparece

#### Scenario: O formulário de correção abre preenchido

- **WHEN** o Mestre autor escolhe corrigir uma atividade já criada
- **THEN** título, descrição, modalidade, formato e produção esperada aparecem com os valores
  gravados, e a natureza não é oferecida

#### Scenario: Levar o formato para fora do presencial avisa sobre a aula

- **WHEN** o Mestre autor corrige para on-line assíncrona uma atividade presencial que declarava
  aula
- **THEN** a aplicação avisa que a aula declarada deixa de valer antes de gravar

#### Scenario: A recusa do núcleo aponta o campo

- **WHEN** o núcleo recusa a correção por campo obrigatório vazio
- **THEN** a aplicação aponta aquele campo e nada é gravado

### Requirement: O bloco Atividades remove a atividade dizendo quantos fatos a apontam

A App 09 SHALL permitir ao Mestre autor remover uma atividade da lista e SHALL **dizer, antes de
confirmar, quantos fatos já apontam para ela** — Resultados lançados, produções entregues,
partidas de quiz, ocorrências de conduta e equipes que a declaram corrente —, buscando a contagem
**no momento em que ele pede a remoção**, nunca ao abrir a tela da trilha. Removida, a atividade
SHALL sair da lista, e a aplicação NEVER SHALL prometer que o Resultado ou o ponto já lançados
saem com ela. A recusa por **partida de quiz aberta** SHALL ser apresentada em linguagem simples,
dizendo que a partida precisa ser encerrada antes. (`RF-09-128`, `RN-09-47`, `RF-09-47`,
`RN-09-46`, PRD-09 §§6.1, 7)

#### Scenario: A confirmação diz quantos fatos apontam

- **WHEN** o Mestre autor pede a remoção de uma atividade que já tem dois Resultados lançados
- **THEN** a aplicação diz que dois Resultados seguem apontando para ela e pede confirmação antes
  de remover

#### Scenario: Atividade sem fato algum é removida direto da confirmação

- **WHEN** o Mestre autor confirma a remoção de uma atividade que nenhum fato aponta
- **THEN** a aplicação a remove e ela sai da lista da missão

#### Scenario: A contagem não é buscada ao abrir a trilha

- **WHEN** o Mestre autor abre a tela da trilha
- **THEN** a aplicação não busca contagem de fato algum até ele pedir a remoção de uma atividade

#### Scenario: Partida aberta é recusada em linguagem simples

- **WHEN** o núcleo recusa a remoção porque corre uma partida de quiz aberta sobre a atividade
- **THEN** a aplicação diz que a partida precisa ser encerrada antes, e a atividade permanece na
  lista

### Requirement: A App 09 declara a forma, o critério e o título curto do prático

Escolhido o tipo **desafio prático**, a tela SHALL pedir ao Mestre autor, ao lado do
enunciado, a **forma de comprovação aceita** — uma entre as seis —, o **critério de aceite** e
o **título curto**. Os três SHALL aparecer **somente** no prático: escolhido o quiz, a tela
NEVER SHALL apresentá-los nem mandá-los ao núcleo. (`RF-09-129` a `RF-09-131`, `RN-09-50`)

#### Scenario: Os três campos aparecem ao escolher o prático

- **WHEN** o Mestre autor abre o bloco do desafio de desbloqueio de uma missão sua e escolhe
  desafio prático
- **THEN** a tela apresenta o enunciado, a escolha da forma de comprovação, o critério de
  aceite e o título curto

#### Scenario: Ao escolher o quiz os três campos saem da tela

- **WHEN** o Mestre autor troca o tipo do desafio de prático para quiz
- **THEN** a tela deixa de apresentar os três campos e grava o quiz sem eles

#### Scenario: A sondagem não apresenta os campos do prático

- **WHEN** o Mestre autor abre o bloco da missão marcada como sondagem
- **THEN** a tela segue sem a escolha entre quiz e prático, e sem nenhum dos três campos,
  porque a sondagem é na forma de quiz (`RF-09-81`)

### Requirement: A tela diz ao Mestre para que serve cada um dos três campos

A tela SHALL dizer, em linguagem do Mestre, que a **forma de comprovação** é o que o
Guerreiro(a) vai poder entregar, que o **critério de aceite** é lido por ele na hora da
entrega e é o que o Mestre vai julgar, e que o **título curto** é o que aparece **na vitrine,
ao lado do nick**. A tela SHALL apresentar as seis formas pelo nome, para escolha, e NEVER
SHALL exigir que o Mestre digite o nome de uma delas. (`RF-09-129` a `RF-09-131`)

#### Scenario: A escolha da forma é por nome, entre as seis

- **WHEN** o Mestre autor escolhe a forma de comprovação do prático
- **THEN** a tela oferece texto, imagem, áudio, vídeo, arquivo e link externo pelo nome, e ele
  escolhe uma

#### Scenario: A tela diz onde o título curto vai aparecer

- **WHEN** o Mestre autor preenche o título curto
- **THEN** a tela diz que é esse título que a vitrine exibe ao lado do nick do Guerreiro(a)

### Requirement: A App 09 reabre os três campos do prático já declarado

A tela SHALL **reabrir** a forma de comprovação, o critério de aceite e o título curto toda vez
que o Mestre autor volta à missão, em sessão nova inclusive, pela mesma leitura que já reabre o
tipo e o enunciado. Prático declarado **antes** desta regra SHALL abrir com os três campos
**vazios** e NEVER SHALL ser apresentado como "sem desafio". (`RF-09-129` a `RF-09-131`,
`RN-09-50`)

#### Scenario: O Mestre autor volta à missão e encontra o que declarou

- **WHEN** o Mestre autor sai da trilha e volta à missão cujo prático ele declarou
- **THEN** a tela apresenta a forma escolhida, o critério de aceite e o título curto como ele
  os gravou

#### Scenario: Prático incompleto abre para ser completado

- **WHEN** o Mestre autor abre a missão de um prático declarado antes desta regra
- **THEN** a tela apresenta o enunciado que existe, os três campos vazios e o desafio como
  prático declarado

### Requirement: A recusa dos campos do prático chega ao Mestre com o motivo

A recusa de qualquer um dos três campos SHALL ser mostrada **no bloco do desafio**, com o
**motivo** que o núcleo deu — o campo que falta ou o teto do título —, nunca como falha
genérica, e NEVER SHALL apagar o que o Mestre já escreveu nos outros campos nem nas perguntas.
A tela SHALL dizer o **teto de 60 caracteres** do título curto antes do envio. (`RF-09-131`,
`RN-09-50`, `RN-09-51`)

#### Scenario: Campo em falta é dito pelo nome

- **WHEN** o Mestre autor grava o prático sem o critério de aceite
- **THEN** a tela diz que falta o critério de aceite, e o enunciado, a forma e o título que ele
  escreveu continuam na tela

#### Scenario: O teto do título é dito antes do envio

- **WHEN** o Mestre autor preenche o título curto do prático
- **THEN** a tela diz o teto de 60 caracteres, antes de ele tentar gravar

### Requirement: A pré-visualização da missão mostra o prático como o Guerreiro(a) o verá

A pré-visualização da missão SHALL apresentar, no desbloqueio prático, a **forma de
comprovação aceita** e o **critério de aceite** ao lado do enunciado — é o que o Guerreiro(a)
lê na hora de entregar. (`RF-09-25`, `RF-09-129`, `RF-09-130`)

#### Scenario: A pré-visualização traz a forma e o critério

- **WHEN** o Mestre autor pré-visualiza uma missão cujo desbloqueio é prático declarado
- **THEN** a pré-visualização mostra o enunciado, a forma de comprovação aceita e o critério de
  aceite

### Requirement: A bancada julga pelos dois vereditos, com o motivo

A bancada SHALL oferecer ao Mestre autor os **dois vereditos** em controles distintos —
**cumpriu** e **publicável** — o campo do **motivo** e, no cumpriu, o **desfecho** da atividade —
realizada, com mérito ou mérito extra por auxílio aos colegas —, e SHALL enviá-los **num ato só**
por Guerreiro(a) ou, no prático em equipe, por equipe. A tela SHALL dizer, em linguagem do Mestre, o que cada veredito faz: que
**cumpriu** abre a missão seguinte e lança o resultado da atividade, com o ponto do desfecho, e
que **publicável** é o que leva
aquela entrega à vitrine pública — e apenas isso.

O controle de **publicável** SHALL ficar indisponível quando a declaração não admite o veredito
— quando o Mestre marcou que **não cumpriu**, e na **entrega presencial**, que não tem
comprovação a publicar —, em vez de ser recusado depois do toque. O **motivo** SHALL ser exigido
na própria tela quando o julgamento nega algo: o controle de julgar SHALL ficar indisponível
enquanto o motivo estiver vazio num julgamento de **não cumpriu** ou de **cumpriu e não
publicável**. A tela SHALL dizer que o motivo é lido **pelo Guerreiro(a)**, e por isso se
escreve em linguagem simples.

A tela SHALL dizer que **não passar não elimina** o Guerreiro(a) e que ele pode entregar de
novo. A recusa do núcleo SHALL chegar ao Mestre **com o motivo**, sem apagar o que ele escreveu
nem o veredito que marcou. Julgada, a pendência SHALL **sair da lista**. (`RF-09-133`,
`RF-09-134`, `RN-09-52`, `RN-09-53`, `RF-09-117`, `RN-09-68`)

#### Scenario: Os dois vereditos e o motivo vão num ato só

- **WHEN** o Mestre autor marca cumpriu e publicável e julga
- **THEN** o núcleo recebe os dois vereditos e o motivo numa única operação, e a pendência sai
  da lista

#### Scenario: A tela diz o que cada veredito faz

- **WHEN** o Mestre autor abre uma pendência da bancada
- **THEN** a tela diz que cumpriu abre a missão seguinte e lança o resultado da atividade, e que
  publicável leva a entrega à vitrine

#### Scenario: Cumpriu pede o desfecho

- **WHEN** o Mestre autor marca cumpriu sem escolher o desfecho
- **THEN** o controle de julgar fica indisponível até ele escolher realizada, com mérito ou
  mérito extra por auxílio

#### Scenario: Publicável fica indisponível no que não cumpriu

- **WHEN** o Mestre autor marca que o Guerreiro(a) não cumpriu
- **THEN** o controle de publicável fica indisponível, sem precisar do toque para ser recusado

#### Scenario: Publicável fica indisponível na entrega presencial

- **WHEN** a pendência é uma declaração de entrega no encontro
- **THEN** o controle de publicável fica indisponível, e a tela diz que não há comprovação a
  publicar

#### Scenario: O motivo é exigido antes do toque

- **WHEN** o Mestre autor marca que não cumpriu e deixa o motivo vazio
- **THEN** o controle de julgar fica indisponível até ele escrever o motivo

#### Scenario: Cumpriu e publicável dispensa o motivo na tela

- **WHEN** o Mestre autor marca cumpriu e publicável, sem escrever motivo
- **THEN** o controle de julgar fica disponível

#### Scenario: A tela diz que não passar não elimina

- **WHEN** o Mestre autor abre a bancada
- **THEN** a tela diz que não passar não elimina o Guerreiro(a) e que ele pode entregar de novo

#### Scenario: A recusa do núcleo chega com o motivo e sem limpar a tela

- **WHEN** o núcleo recusa o julgamento
- **THEN** a tela apresenta o motivo da recusa, e o veredito marcado e o texto escrito
  permanecem como estavam

### Requirement: A linha da missão corrige e move a missão

A App 09 SHALL oferecer, em cada missão listada na trilha, o caminho de **corrigi-la** — título,
nível de dificuldade, obrigatoriedade, etapa do ciclo e sondagem — e de **movê-la** para cima ou
para baixo, em qualquer situação da trilha. A correção SHALL reaproveitar o formulário da
criação, já preenchido com o que está gravado, e NEVER SHALL oferecer a posição como campo. A
aplicação SHALL apresentar a recusa do núcleo com o motivo que ele declarou, nunca com código
de erro cru. Depois do movimento, a lista SHALL apresentar as missões na ordem que o núcleo
gravou. (`RF-09-136`, `RF-09-137`, `RN-09-57`)

#### Scenario: O Mestre corrige o título da missão

- **WHEN** o Mestre autor abre a correção de uma missão, troca o título e confirma
- **THEN** a aplicação grava a correção e passa a apresentar o título corrigido na linha

#### Scenario: A correção que muda a etapa leva a missão de página

- **WHEN** o Mestre autor corrige a etapa de uma missão de desenvolvimento para marcos
- **THEN** a missão deixa de aparecer em desenvolvimento e passa a aparecer em marcos

#### Scenario: O Mestre sobe uma missão

- **WHEN** o Mestre autor comanda subir a missão da terceira posição
- **THEN** a lista passa a apresentá-la na segunda posição, e a que estava ali na terceira

#### Scenario: A recusa do movimento chega com o motivo

- **WHEN** o Mestre autor comanda descer a missão de sondagem
- **THEN** a aplicação apresenta o motivo que o núcleo declarou, e a ordem segue a mesma

### Requirement: A tela avisa antes da correção que despublica a trilha

Quando o Mestre autor confirma a correção que desmarca a sondagem de trilha **publicada**, a App
09 SHALL dizer, **antes** de gravar, que a trilha sai do ar e que vai faltar a missão de
sondagem para publicar de novo, e SHALL gravar só se o Mestre confirmar. Depois de gravar, a
tela SHALL apresentar a trilha como despublicada, com o motivo da resposta, sem precisar
recarregar. Correção que não despublica NEVER SHALL pedir essa confirmação. (`RF-09-139`,
`RN-09-59`)

#### Scenario: O aviso aparece antes de gravar

- **WHEN** o Mestre autor desmarca a sondagem de missão de trilha publicada e confirma o
  formulário
- **THEN** a tela diz que a trilha vai sair do ar e que falta a sondagem, e nada é gravado ainda

#### Scenario: O Mestre desiste

- **WHEN** o Mestre autor recusa o aviso
- **THEN** nada é gravado e a trilha segue publicada

#### Scenario: O Mestre confirma

- **WHEN** o Mestre autor confirma o aviso
- **THEN** a correção é gravada e a tela apresenta a trilha despublicada, com o motivo

#### Scenario: Correção comum não pede confirmação

- **WHEN** o Mestre autor corrige o título de missão de trilha publicada
- **THEN** a aplicação grava sem pedir confirmação de despublicação

### Requirement: O Mestre declara os materiais da missão no formulário dela

O formulário da missão da App 09 SHALL oferecer ao **Mestre autor**, na **criação** e na
**correção**, o campo **Materiais necessários para a aula**: uma lista de nomes em que ele
**acrescenta** um item por vez e **remove** qualquer um. O campo SHALL ser opcional e SHALL
trazer exemplos ("cola, jumpers, papel") como dica. Na correção, o formulário SHALL abrir com
os materiais gravados. Item em branco NEVER SHALL ser acrescentado.

A linha da missão na trilha SHALL mostrar os materiais declarados; missão sem materiais NEVER
SHALL exibir rótulo vazio. (`RF-09-140`, `RN-09-61`)

#### Scenario: O Mestre declara materiais ao criar a missão

- **WHEN** o Mestre autor acrescenta "cola" e "jumpers" e salva a missão nova
- **THEN** a aplicação manda `materiais` com os dois nomes, e a linha da missão os mostra

#### Scenario: A correção abre com os materiais gravados

- **WHEN** o Mestre autor abre a correção de uma missão que declara "papel"
- **THEN** o campo dos materiais traz "papel", e removê-lo e salvar manda a lista vazia

#### Scenario: Item em branco não entra na lista

- **WHEN** o Mestre autor aciona acrescentar com o campo em branco
- **THEN** nenhum item é acrescentado

#### Scenario: Missão sem materiais não mostra rótulo

- **WHEN** a trilha tem missão sem materiais
- **THEN** a linha dessa missão não exibe o rótulo dos materiais

### Requirement: A App 09 declara, opcional, o kit que o prático apresenta

Escolhido o tipo **desafio prático**, a tela SHALL oferecer ao Mestre autor a escolha
**opcional** do **kit apresentado**, entre as **recompensas de marco já declaradas na trilha**,
cada uma pelo **nome do tipo de recurso** e pela **missão do marco**, com a opção de **nenhum
kit**. A tela SHALL dizer, em linguagem do Mestre, que a comprovação aprovada vira o primeiro
registro daquele kit e abre a customização dele, e que é ele quem diz o que é kit — camisa e
livro não são. No **quiz** e na **sondagem** a escolha NEVER SHALL aparecer nem o campo ser
mandado ao núcleo. (`RF-09-141`)

#### Scenario: O Mestre autor escolhe o kit entre as recompensas da trilha

- **WHEN** o Mestre autor escolhe desafio prático numa trilha com recompensas de marco
  declaradas
- **THEN** a tela oferece cada recompensa pelo tipo de recurso e pela missão do marco, mais a
  opção de nenhum kit, e grava o prático com o kit escolhido

#### Scenario: O kit é opcional

- **WHEN** o Mestre autor grava o prático sem escolher kit
- **THEN** a tela grava o prático normalmente, com o kit nulo

#### Scenario: Trilha sem recompensa declarada aponta o caminho

- **WHEN** o Mestre autor escolhe desafio prático numa trilha sem recompensa de marco
  declarada
- **THEN** a tela diz que não há recompensa para escolher como kit e que ela se declara no
  bloco da recompensa pelo desbloqueio, e grava o prático sem kit

#### Scenario: O quiz não mostra nem manda o kit

- **WHEN** o Mestre autor troca o tipo do desafio de prático para quiz e grava
- **THEN** a escolha do kit sai da tela e o quiz vai ao núcleo sem o campo

### Requirement: A App 09 reabre o kit declarado e o reenvia a cada declaração

A tela SHALL **reabrir** o kit declarado toda vez que o Mestre autor volta à missão, em sessão
nova inclusive, pela mesma leitura que reabre os demais campos do prático, e SHALL **reenviá-lo**
em toda nova declaração do prático: como declarar de novo substitui o kit, inclusive por
nenhum, corrigir outro campo NEVER SHALL apagar o kit. O kit declarado SHALL ser apresentado
pelo nome que a leitura traz, mesmo quando a lista das recompensas da trilha não carregou.
O resumo recolhido do desafio prático SHALL dizer o kit declarado, quando houver. A recusa do
campo pelo núcleo SHALL ser mostrada no bloco do desafio, com o motivo, sem apagar o que o
Mestre escreveu nos outros campos. (`RF-09-141`)

#### Scenario: O Mestre autor volta à missão e encontra o kit

- **WHEN** o Mestre autor sai da trilha e volta à missão cujo prático declarou um kit
- **THEN** a escolha do kit abre na recompensa que ele declarou

#### Scenario: Corrigir o critério não apaga o kit

- **WHEN** o Mestre autor corrige o critério de aceite de um prático com kit declarado e grava
- **THEN** a declaração vai ao núcleo com o mesmo kit, e o kit segue declarado

#### Scenario: A recusa do kit chega com o motivo

- **WHEN** o núcleo recusa o kit escolhido por não ser recompensa de marco da trilha
- **THEN** a tela mostra o motivo no bloco do desafio, e os demais campos seguem como o Mestre
  os escreveu

### Requirement: A declaração de recompensa não oferece tipo de recurso desativado

O seletor de tipo de recurso da **declaração de recompensa** do desbloqueio NEVER SHALL oferecer
tipo **desativado** no catálogo. A recompensa já declarada com um tipo que foi desativado depois
SHALL seguir apresentada junto da missão, com o nome do tipo, e a fila de entregas pendentes
SHALL seguir apresentando-a. (`RF-07-52`, `RF-09-84`)

#### Scenario: O seletor da recompensa não oferece tipo desativado

- **WHEN** o Mestre autor abre a declaração de recompensa e há um tipo de recurso desativado
- **THEN** o tipo desativado não aparece entre os tipos que ele pode escolher

#### Scenario: A recompensa já declarada segue com o nome do tipo

- **WHEN** a missão tem recompensa declarada com um tipo que foi desativado depois
- **THEN** a recompensa segue apresentada junto da missão, com o nome do tipo

### Requirement: A missão inteira se recolhe quando a etapa tem mais de uma

Quando a etapa aberta tem **mais de uma missão**, a App 09 SHALL apresentar cada missão
como **bloco recolhível** que **nasce fechado**, com posição, título e o resumo do estado da
missão na linha fechada; aberto, o bloco SHALL trazer a missão inteira, como hoje. Etapa com
**uma só missão** SHALL apresentá-la aberta, sem o bloco. (`RF-09-142`, `RF-09-03`)

#### Scenario: Etapa com várias missões nasce com todas recolhidas

- **WHEN** o Mestre autor abre uma etapa com duas missões
- **THEN** a aplicação apresenta as duas recolhidas, na ordem da posição, cada uma com posição,
  título e o resumo do estado, e nenhum ato nem bloco interno de nenhuma delas fica alcançável

#### Scenario: O Mestre mostra e oculta uma missão

- **WHEN** o Mestre autor aciona "Mostrar" na segunda missão da etapa
- **THEN** a aplicação apresenta a segunda missão inteira, a primeira segue recolhida, e o
  controle da segunda passa a dizer "Ocultar"

#### Scenario: Etapa com uma só missão fica aberta

- **WHEN** o Mestre autor abre uma etapa com uma só missão
- **THEN** a aplicação apresenta a missão inteira, sem controle de mostrar e ocultar

#### Scenario: Sondagem recolhida se identifica pela linha

- **WHEN** o Mestre autor abre a etapa de abertura com a sondagem e outra missão
- **THEN** a linha recolhida da sondagem a declara como sondagem

### Requirement: O Mestre abre a ficha do Guerreiro(a) da comunidade do vínculo

A App 09 SHALL listar os **Guerreiros e Guerreiras ativos das comunidades do vínculo vigente**
do Mestre em sessão, por **nick e avatar** — nunca imagem real, nome civil ou contato —, e
SHALL abrir, de cada um, a **ficha** com o histórico de pontuação. Guerreiro(a) de comunidade
sem vínculo do Mestre NEVER SHALL aparecer na lista. (`RF-09-143`, `RN-09-18`, `RN-01-68`)

#### Scenario: A lista traz só a comunidade do vínculo

- **WHEN** o Mestre abre a lista de Guerreiros e Guerreiras
- **THEN** a App 09 mostra, por nick e avatar, só os ativos das comunidades do seu vínculo
  vigente

#### Scenario: A lista leva à ficha

- **WHEN** o Mestre escolhe um Guerreiro(a) da lista
- **THEN** a App 09 abre a ficha dele, com o nick, o avatar e o histórico de pontuação

### Requirement: A ficha mostra o histórico de pontuação com os saldos

A ficha do Guerreiro(a) na App 09 SHALL mostrar os **saldos** — o regular de cada trilha ou
poder e as duas contas de ponto extra, separadas e rotuladas — e, abaixo, o **histórico** do
mais recente ao mais antigo: data, origem em linguagem simples, valor com sinal, conta, trilha
ou poder e, na ocorrência de conduta, o motivo. Ponto regular e ponto extra SHALL aparecer cada
um com o seu glifo, ficha e rótulo. A lista SHALL carregar mais lançamentos sob pedido, pela
paginação do núcleo. (`RF-09-144`, documento 15 §9, invariante 24)

#### Scenario: A ficha mostra saldos e lançamentos

- **WHEN** a ficha de um Guerreiro(a) com pontuação é aberta
- **THEN** a App 09 mostra os saldos regular e extra e, abaixo, os lançamentos do mais recente
  ao mais antigo

#### Scenario: Conduta aparece com motivo e débito

- **WHEN** o histórico traz uma ocorrência de conduta
- **THEN** a linha mostra a data, o débito com sinal negativo, a trilha e o motivo

#### Scenario: Ficha sem pontuação

- **WHEN** a ficha de um Guerreiro(a) que nunca pontuou é aberta
- **THEN** a App 09 mostra os saldos em zero e o aviso de que ainda não há lançamento

#### Scenario: Recusa do núcleo aparece como tal

- **WHEN** o núcleo responde 403 à leitura do histórico
- **THEN** a App 09 mostra a causa que o núcleo declarou, sem disfarçá-la de lista vazia

### Requirement: O Mestre declara a cadência de retomada, com 2, 7 e 21 dias sugeridos

A App 09 SHALL permitir ao Mestre autor declarar a **cadência de retomada** de uma missão ou
deixá-la **sem retomada**. Na missão sem cadência gravada, o campo SHALL abrir **preenchido com
2, 7 e 21 dias** como **sugestão**, alterável à vontade e NEVER gravada sem ele confirmar; a
missão com cadência gravada SHALL abrir com a dela. (`RF-09-83`, `RF-09-116`, `RF-09-101`)

#### Scenario: Mestre declara a cadência

- **WHEN** o Mestre autor declara a cadência de retomada de uma missão dele
- **THEN** a aplicação a grava na missão e a apresenta junto dela

#### Scenario: Missão sem retomada é aceita

- **WHEN** o Mestre autor deixa a missão sem cadência de retomada
- **THEN** a aplicação a aceita, e a missão fica sem retomada declarada

#### Scenario: A sugestão vem preenchida e alterável

- **WHEN** o Mestre autor abre o bloco de cadência de uma missão sem cadência gravada
- **THEN** o campo aparece preenchido com 2, 7 e 21 dias, a missão continua sem retomada
  declarada, e ele altera, apaga ou confirma o valor antes de qualquer gravação

#### Scenario: A cadência gravada prevalece sobre a sugestão

- **WHEN** o Mestre autor abre o bloco de cadência de uma missão que já tem cadência gravada
- **THEN** o campo traz a cadência gravada, e não a de 2, 7 e 21 dias

### Requirement: Os blocos da missão começam pelo conteúdo e fecham pela pré-visualização

A App 09 SHALL apresentar os blocos de cada missão nesta ordem: **conteúdo**, **bibliografia**,
**cadência de retomada**, **atividades**, **desafio de desbloqueio**, **recompensa pelo
desbloqueio**, **desafios de coleta** e **ODS da missão**, com a **pré-visualização** depois de
todos — a ordem da fatia 17, sem o template. (`RF-09-14`, `RF-09-21`, `RF-09-83`,
`RF-09-69`, `RF-09-26`, `RF-09-84`, `RF-09-27`, `RF-09-98`, `RF-09-25`)

#### Scenario: A missão abre pelo conteúdo e fecha pela pré-visualização

- **WHEN** o Mestre autor abre uma missão da sua trilha
- **THEN** o primeiro bloco é o conteúdo, o último é o ODS da missão, a pré-visualização vem
  depois de todos, e não há bloco de template da missão

#### Scenario: A condição vem antes do que ela paga

- **WHEN** o Mestre autor percorre os blocos da missão
- **THEN** o desafio de desbloqueio aparece antes da recompensa pelo desbloqueio

#### Scenario: Conteúdo e bibliografia ficam juntos

- **WHEN** o Mestre autor percorre os blocos da missão
- **THEN** a bibliografia vem imediatamente depois do conteúdo

### Requirement: A declaração de recompensa oferece só tipo de recompensa

O seletor de tipo de recurso da declaração de recompensa de marco da App 09 SHALL oferecer só
tipo ativo de finalidade **recompensa**. (`RF-09-71`, `RF-09-84`, `RF-07-53`)

#### Scenario: O lanche não aparece como recompensa

- **WHEN** o Mestre abre a declaração de recompensa com um tipo de consumo do encontro e um de
  recompensa no catálogo
- **THEN** o seletor oferece só o de recompensa

### Requirement: Minhas turmas rotula a aula realizada sem lastro

Minhas turmas da App 09 SHALL apresentar a situação **realizada sem lastro** pelo rótulo
"Realizada sem lastro", como apresenta as demais. (`RF-07-55`, `RF-01-91`)

#### Scenario: A turma da aula pendente que terminou aparece realizada sem lastro

- **WHEN** Minhas turmas traz uma aula na situação realizada sem lastro
- **THEN** a aula aparece com o rótulo "Realizada sem lastro"

### Requirement: A fila de entregas pendentes não pede o ponto de apoio

A fila de entregas pendentes da App 09 NEVER SHALL pedir o ponto de apoio: o núcleo tira o
recurso da aula imediatamente anterior da comunidade. A confirmação SHALL enviar só o
Guerreiro(a), e a recusa por falta de aula anterior SHALL ser dita em linguagem simples.
(`RF-09-76`, `RF-07-13`)

#### Scenario: A confirmação não tem seletor de ponto de apoio

- **WHEN** o Mestre abre a fila de entregas pendentes
- **THEN** a pendência oferece só a confirmação, sem seletor de ponto de apoio, e a confirmação
  envia apenas o Guerreiro(a)

### Requirement: A bancada de julgamento diz quando a aprovação entregou a recompensa

Julgado cumprido o prático, a bancada da App 09 SHALL dizer, quando a resposta trouxer
recompensa entregue, que a recompensa foi entregue no mesmo ato; sem recompensa entregue, SHALL
seguir como está. (`RF-09-146`, `RN-09-63`)

#### Scenario: A aprovação que entregou avisa

- **WHEN** o Mestre julga cumprido e o núcleo devolve uma recompensa entregue
- **THEN** a bancada diz que a recompensa foi entregue

### Requirement: A App 09 apresenta a necessidade da recompensa com a trilha

A lista de necessidades da App 09 SHALL apresentar também a necessidade da **recompensa de
marco** das comunidades do Mestre, com a **trilha** no lugar da data e do horário da aula, e o
tipo de recurso, a quantidade que falta, o valor em moedas e o ponto de apoio, sem reais e sem
pessoa. (`RF-09-56`, `RF-07-54`)

#### Scenario: O Mestre vê a falta da recompensa da comunidade dele

- **WHEN** o Mestre abre a área de recursos e falta recompensa de marco na comunidade dele
- **THEN** a aplicação apresenta a necessidade com a trilha, o tipo, a quantidade que falta,
  o valor em moedas e o ponto de apoio

### Requirement: O Mestre absorve a necessidade da recompensa no mesmo ato

A absorção a partir da necessidade da recompensa SHALL declarar a **comunidade** e a
**trilha** no lugar da aula, com o tipo e o ponto de apoio da necessidade, nunca escolhidos à
parte, e SHALL seguir o mesmo ato de confirmação, valor de origem e comprovante da absorção da
aula. A tela NEVER SHALL dizer que confirma aula, porque a necessidade da recompensa não tem
aula. (`RF-09-57`, `RF-07-28`, `RF-07-54`)

#### Scenario: A absorção da recompensa envia comunidade e trilha

- **WHEN** o Mestre confirma a absorção de uma necessidade de recompensa
- **THEN** a aplicação envia a comunidade, a trilha, o tipo e o ponto de apoio dela, sem aula

### Requirement: A pré-visualização mostra ao autor o que ele declarou para o desbloqueio

A pré-visualização da missão SHALL apresentar, num trecho próprio dito como o que o
Guerreiro(a) não vê na missão, a recompensa pelo desbloqueio e os detalhes do desafio que o
Mestre autor declarou, sem gravar coisa alguma: da recompensa, só o **nome do tipo de
recurso**, NEVER a quantidade (`RF-09-84`); no prático, o **título curto** e o **kit
apresentado** (`RF-09-131`, `RF-09-141`); no quiz, o **corte** de aprovação, que a sondagem não
tem (`RN-05-45`, `RN-05-46`). (`RF-09-25`)

#### Scenario: A pré-visualização traz a recompensa pelo desbloqueio, sem quantidade

- **WHEN** o Mestre autor pré-visualiza uma missão com recompensa pelo desbloqueio declarada
- **THEN** a pré-visualização mostra o nome do tipo de recurso de cada recompensa, sem a
  quantidade

#### Scenario: A pré-visualização diz que não há recompensa

- **WHEN** o Mestre autor pré-visualiza uma missão sem recompensa pelo desbloqueio
- **THEN** a pré-visualização diz que nenhuma recompensa pelo desbloqueio foi declarada

#### Scenario: A pré-visualização traz o título curto e o kit do prático

- **WHEN** o Mestre autor pré-visualiza uma missão cujo prático tem título curto e kit
  apresentado declarados
- **THEN** a pré-visualização mostra o título curto e o nome do recurso do kit

#### Scenario: Prático antigo, sem título nem kit

- **WHEN** o Mestre autor pré-visualiza um prático declarado sem título curto nem kit
  (`RN-09-50`)
- **THEN** a pré-visualização não mostra nenhum dos dois, e o resto do desafio segue exibido

#### Scenario: A pré-visualização traz o corte do quiz

- **WHEN** o Mestre autor pré-visualiza uma missão com quiz de desbloqueio
- **THEN** a pré-visualização diz que passa quem acerta ao menos 60% das perguntas

#### Scenario: A sondagem não tem corte

- **WHEN** o Mestre autor pré-visualiza a missão de sondagem
- **THEN** a pré-visualização diz que a trilha abre assim que o Guerreiro(a) responde, sem o
  corte de 60%

### Requirement: O Mestre lança o resultado de uma atividade na tela da aula

A App 09 SHALL lançar a atividade do Mestre **na tela da aula**, num formulário no molde da
ocorrência de conduta: atividade numa **lista de seleção**, Guerreiro(a) **pelo nick**,
comprovante, momento do fato e **desfecho** entre os três valores, **um Guerreiro(a) por
envio**. NEVER SHALL listar as atividades com botão ao lado, nem pedir identificador técnico.
Recusa em linguagem simples (`RN-09-16`). (`RF-09-43`, `RF-09-44`, `RF-09-148`, `RF-09-49`,
`RN-09-18`)

#### Scenario: O Mestre lança o resultado de um Guerreiro(a)

- **WHEN** o Mestre escolhe a atividade na lista, digita o nick, anexa o comprovante, informa o
  momento e o desfecho e envia
- **THEN** a aplicação envia o lançamento daquele Guerreiro(a), confirma o registro e limpa o
  nick, o comprovante e o julgamento, mantendo a atividade escolhida

#### Scenario: Nick não encontrado é recusado na tela

- **WHEN** o Mestre envia com um nick que não está entre os Guerreiros e Guerreiras ativos das
  comunidades dele
- **THEN** a aplicação diz em linguagem simples que não encontrou o nick, sem enviar ao núcleo

#### Scenario: Sem atividade escolhida o envio é recusado na tela

- **WHEN** o Mestre envia sem escolher a atividade
- **THEN** a aplicação pede a atividade, sem enviar ao núcleo

#### Scenario: A recusa chega em linguagem simples

- **WHEN** o núcleo recusa o lançamento
- **THEN** a aplicação mostra o que impediu em linguagem simples, sem código nem jargão

### Requirement: O lançamento anexa o comprovante numa das seis formas

O formulário SHALL pedir a **forma** do comprovante — texto, imagem, áudio, vídeo, arquivo ou
link externo — e, conforme ela, o texto, o endereço ou o arquivo, que SHALL subir antes do
envio do lançamento. Sem comprovante, o envio SHALL ser recusado na tela. Falha do envio do
arquivo SHALL ser dita em linguagem simples, sem lançar. A tela SHALL exibir o aviso de coleta
do comprovante. (`RF-09-149`, `RN-09-64`, `RN-09-16`)

#### Scenario: O Mestre anexa uma foto

- **WHEN** o Mestre escolhe a forma imagem, seleciona a foto e envia o lançamento
- **THEN** a aplicação sobe a foto, lança o Resultado referenciando-a e confirma o registro

#### Scenario: Sem comprovante o envio é recusado na tela

- **WHEN** o Mestre envia o lançamento sem texto, endereço ou arquivo do comprovante
- **THEN** a aplicação pede o comprovante, sem enviar ao núcleo

### Requirement: O lançamento pede o julgamento do prático quando ele é exigido

Escolhidos a atividade e o nick, a App 09 SHALL consultar a situação do prático e, quando a
atividade é a **marcada como prático** e o julgamento é **exigido**, apresentar o critério de aceite, a forma aceita, a entrega
do Guerreiro(a) se houver, e os campos **cumpriu**, **publicável** e **motivo**. Sem prático
pendente, e em qualquer outra atividade da missão, os campos NEVER SHALL aparecer.
(`RF-09-150`, `RN-09-65`, `RN-09-66`, `RF-09-133`,
`RF-09-134`)

#### Scenario: Prático pendente abre o julgamento no formulário

- **WHEN** o Mestre escolhe a atividade marcada como prático, que o Guerreiro(a) ainda não
  cumpriu
- **THEN** a aplicação mostra o critério de aceite, a forma aceita, a entrega do Guerreiro(a)
  quando houver, e os campos do julgamento

#### Scenario: Sem declaração, a tela avisa que o comprovante vira a comprovação

- **WHEN** o julgamento é exigido e o Guerreiro(a) não declarou o prático
- **THEN** a aplicação diz que o comprovante do lançamento será a comprovação do prático e que
  ele precisa estar na forma aceita

#### Scenario: Prático cumprido não mostra julgamento

- **WHEN** o Mestre escolhe outra atividade da missão que tem prático, ou a marcada cujo prático
  aquele Guerreiro(a) já cumpriu
- **THEN** a aplicação não mostra os campos do julgamento

### Requirement: A tela da aula lista os resultados lançados nela

A tela da aula SHALL listar os **resultados lançados nesta aula** nas atividades do Mestre —
nick, atividade, desfecho e o comprovante: o texto, o endereço, ou o arquivo aberto a pedido.
Lista vazia e falha da leitura SHALL ser ditas em linguagem simples, sem travar o formulário; a
lista SHALL se atualizar depois de cada lançamento. (`RF-09-151`, `RN-09-18`, `RN-09-16`)

#### Scenario: O Mestre vê o que lançou

- **WHEN** o Mestre lança o resultado de um Guerreiro(a)
- **THEN** a lista dos lançados nesta aula passa a mostrá-lo, com o comprovante

#### Scenario: O Mestre abre o comprovante em mídia

- **WHEN** o Mestre pede para abrir o comprovante em vídeo de um lançamento
- **THEN** a aplicação busca os bytes e os apresenta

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

### Requirement: A App 09 marca a atividade da missão como prático

No desafio de desbloqueio em forma de prático, a App 09 SHALL oferecer ao Mestre autor a
**escolha de uma atividade da missão** como o prático, em lugar do enunciado escrito à parte, e
SHALL mostrar o título e a descrição dela como o que o Guerreiro(a) vai ler. Missão sem atividade
SHALL dizer que é preciso cadastrar uma antes. Atividade em equipe de formato on-line NEVER SHALL
ser oferecida, e a tela SHALL dizer que o prático em equipe é presencial. A tela SHALL dizer que o
ponto do prático é o da atividade e que lançar o resultado dela é o julgamento. Missão com prático
declarado à parte, sem atividade marcada, SHALL ser sinalizada para que o Mestre a marque.
(`RF-09-155`, `RN-09-69`, `RN-09-70`)

#### Scenario: O Mestre escolhe a atividade do prático

- **WHEN** o Mestre autor escolhe prático no desafio de uma missão com duas atividades
- **THEN** a tela lista as duas para ele marcar uma, e mostra o título e a descrição da marcada
  como enunciado

#### Scenario: Prático antigo é sinalizado

- **WHEN** o Mestre autor abre uma missão com prático declarado antes desta regra
- **THEN** a tela avisa que a atividade do prático precisa ser marcada, e que até lá a entrega
  não é julgada
