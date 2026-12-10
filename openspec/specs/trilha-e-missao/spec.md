## Purpose

A trilha é a unidade de organização do aprendizado e a missão é a menor unidade de progressão
dentro dela. Esta capacidade cobre a trilha de autoria de um Mestre e vinculada a um poder, a sua
natureza de bem comum da plataforma, as missões ordenadas com dificuldade declarada, a distinção
entre obrigatória e opcional e a missão de sondagem que abre toda trilha.

## Requirements

### Requirement: A trilha pertence a um poder e a um Mestre autor

O núcleo SHALL manter a trilha com nome, objetivo, área do conhecimento, o **poder** a que se
vincula e o **Mestre autor**. O poder SHALL ser obrigatório e SHALL vir do catálogo. Toda escrita
SHALL gravar autoria, data e hora. (`RF-01-20`, `RF-01-03`, PRD-01 §8, 02 §3, 11 §2.1)

#### Scenario: Trilha criada com poder e autor

- **WHEN** um Mestre em sessão cria uma trilha com nome, objetivo, área do conhecimento e um
  poder do catálogo
- **THEN** o núcleo grava a trilha com aquele Mestre como autor, com data e hora com fuso

#### Scenario: Trilha sem poder é recusada

- **WHEN** chega uma trilha sem poder vinculado
- **THEN** o núcleo responde 422 indicando o campo em falta e nada é gravado

### Requirement: A trilha é bem comum da plataforma

O núcleo NEVER SHALL vincular a trilha a uma Comunidade Virtual. A consulta de trilha NEVER SHALL
exigir filtro por comunidade nem restringir o resultado por ela: publicada, a trilha alcança todas
as comunidades. O filtro por comunidade de `RF-01-18` SHALL recair sobre o **percurso do
Guerreiro(a)**, nunca sobre a trilha. (`RN-01-42`, `RF-01-18`, 02 §3)

#### Scenario: Consulta de trilha sem informar comunidade

- **WHEN** chega uma consulta de trilhas sem parâmetro de comunidade
- **THEN** o núcleo responde normalmente, sem exigir o filtro e sem recusar por 422

#### Scenario: A mesma trilha alcança comunidades diferentes

- **WHEN** personas vinculadas a Comunidades Virtuais diferentes consultam as trilhas publicadas
- **THEN** as duas enxergam a mesma trilha publicada

#### Scenario: Não há comunidade na trilha

- **WHEN** se procura no núcleo um vínculo de comunidade na entidade trilha
- **THEN** nenhum existe: a comunidade é atributo do Guerreiro(a) e do percurso dele

### Requirement: Só o Mestre autor escreve na sua trilha

O núcleo SHALL restringir a escrita de uma trilha, das missões dela e das atividades dela ao
**Mestre autor** da trilha e a **Admin**. Mestre que não é o autor SHALL receber **403**, ainda
que o papel dele permita escrever trilhas em geral. A leitura de trilha publicada SHALL seguir a
regra da capacidade, não a autoria. A **correção** e o **movimento** da missão são exceção: SHALL
ter autoria **estrita**, e o Admin SHALL receber **403**, como a correção do conteúdo e da
atividade. (`RF-01-16`, `RN-09-56`, PRD-01 §4)

#### Scenario: Mestre autor altera a sua trilha

- **WHEN** o Mestre autor de uma trilha altera a trilha ou uma missão dela
- **THEN** o núcleo executa a alteração e grava a autoria

#### Scenario: Outro Mestre é recusado

- **WHEN** um Mestre que não é o autor tenta alterar a trilha
- **THEN** o núcleo responde 403 e a trilha permanece como estava

#### Scenario: Admin alcança qualquer trilha

- **WHEN** um Admin acrescenta missão a uma trilha de que não é autor
- **THEN** o núcleo executa a escrita, porque a matriz do PRD-01 §4 dá tudo ao Admin

#### Scenario: Admin não corrige nem move a missão

- **WHEN** um Admin corrige ou move uma missão de trilha de que não é autor
- **THEN** o núcleo responde 403 e a missão permanece como estava

### Requirement: A trilha tem situação de rascunho, publicada ou despublicada

O núcleo SHALL manter a situação da trilha entre **rascunho**, **publicada** e
**despublicada** — três valores, conforme o PRD-09 §8 e a decisão do fundador de 2026-08-22. A
trilha em rascunho SHALL ser visível apenas ao Mestre autor e a Admin, e NEVER SHALL aparecer em
consulta pública. A trilha **despublicada** SHALL ser editável pelo Mestre autor como se fosse
rascunho, sem que a situação dela vire `rascunho`, e NEVER SHALL aparecer em consulta pública. O
fluxo que muda a situação — publicação, travas e despublicação — é do PRD-09; aqui nasce a
situação. (`RF-01-20`, `RF-09-04`, `RF-09-11`, PRD-01 §8, PRD-09 §8)

#### Scenario: Rascunho não aparece a quem não é o autor

- **WHEN** uma persona que não é o Mestre autor nem Admin consulta as trilhas
- **THEN** as trilhas em rascunho não aparecem no resultado

#### Scenario: O Mestre autor vê o próprio rascunho

- **WHEN** o Mestre autor consulta as suas trilhas
- **THEN** as trilhas dele em rascunho aparecem no resultado

#### Scenario: Despublicada não aparece em consulta pública

- **WHEN** uma consulta pública alcança uma trilha despublicada
- **THEN** a trilha não é devolvida

#### Scenario: O Mestre autor edita a trilha despublicada

- **WHEN** o Mestre autor acrescenta ou altera missão de uma trilha despublicada
- **THEN** o núcleo aceita a escrita e a situação permanece despublicada

### Requirement: A publicação da trilha confere três travas e nenhuma outra

O núcleo SHALL publicar a trilha a pedido do **Mestre autor**, sem aprovação prévia de Admin
nem de outro Mestre, conferindo antes de qualquer escrita: **missão de sondagem** declarada, ao
menos **um desafio de coleta de dados reais** em alguma missão da trilha, e **culminância**
declarada. Faltando qualquer uma, o núcleo SHALL responder **422** nomeando **todas** as que
faltam, e a situação SHALL permanecer inalterada. O lastro de recompensa de marco NEVER SHALL
ser conferido na publicação. Pedido de publicação por Mestre que não é o autor SHALL responder
**403**. (`RF-09-05`, `RF-09-06`, `RF-09-07`, `RF-09-08`, `RF-09-82`, `RN-09-01`, `RN-09-02`,
`RN-09-03`, `RN-09-27`, `RN-09-29`, invariante 5)

#### Scenario: Trilha completa é publicada pelo autor

- **WHEN** o Mestre autor publica trilha que tem sondagem, desafio de coleta e culminância
- **THEN** o núcleo grava a situação publicada e devolve a trilha

#### Scenario: Trilha sem culminância é recusada

- **WHEN** o Mestre autor publica trilha com sondagem e desafio de coleta, e sem culminância
- **THEN** o núcleo responde 422 dizendo que falta a culminância, e a trilha segue como estava

#### Scenario: Trilha sem desafio de coleta é recusada

- **WHEN** o Mestre autor publica trilha com sondagem e culminância, e sem desafio de coleta
- **THEN** o núcleo responde 422 dizendo que falta o desafio de coleta

#### Scenario: Trilha sem missão de sondagem é recusada

- **WHEN** o Mestre autor publica trilha com desafio de coleta e culminância, e sem sondagem
- **THEN** o núcleo responde 422 dizendo que falta a missão de sondagem

#### Scenario: A recusa nomeia todas as travas que faltam

- **WHEN** o Mestre autor publica trilha à qual faltam as três
- **THEN** a recusa nomeia as três, e não apenas a primeira encontrada

#### Scenario: Recompensa de marco sem lastro não impede a publicação

- **WHEN** o Mestre autor publica trilha cujo marco promete recompensa sem lastro
- **THEN** o núcleo publica a trilha, porque o lastro é conferido na entrega

#### Scenario: Mestre que não é o autor é recusado

- **WHEN** um Mestre que não é o autor pede a publicação da trilha
- **THEN** o núcleo responde 403 e a situação permanece inalterada

### Requirement: A trilha publicada declara a licença e credita o Mestre autor

O núcleo SHALL entregar a trilha publicada em leitura **pública**, com a licença **CC BY-SA**
do conteúdo e o crédito ao **Mestre autor**. A leitura pública SHALL servir somente trilha na
situação publicada: rascunho e despublicada SHALL responder como não encontrada.
(`RF-09-09`, `RN-09-05`, PRD-09 §9)

#### Scenario: Leitura pública da trilha publicada

- **WHEN** a trilha publicada é consultada na rota pública
- **THEN** o núcleo devolve a trilha com a licença CC BY-SA e o crédito ao Mestre autor

#### Scenario: Rascunho não é servido na rota pública

- **WHEN** uma trilha em rascunho é consultada na rota pública
- **THEN** o núcleo responde como não encontrada

#### Scenario: Despublicada não é servida na rota pública

- **WHEN** uma trilha despublicada é consultada na rota pública
- **THEN** o núcleo responde como não encontrada

### Requirement: Só o Admin despublica, sempre com motivo, e o autor lê o motivo

O núcleo SHALL permitir que **somente Admin** despublique trilha publicada **a pedido**, **sempre
com motivo** — pedido sem motivo SHALL responder 422 e pedido de Mestre SHALL responder **403**.
A única despublicação que não é pedido do Admin é a que decorre da correção da missão que tira
a sondagem da trilha publicada, de que trata o requisito próprio. (`RN-09-59`) A
despublicação SHALL gravar, junto da situação, o **motivo**, o **autor** do ato, o **papel**
dele e o **momento**, e o núcleo SHALL entregar o motivo ao **Mestre autor** na leitura das
trilhas dele. Despublicar NEVER SHALL alterar missão, atividade, resultado, presença ou
pontuação já gravados: o percurso já realizado pelos Guerreiros e Guerreiras permanece
íntegro. (`RF-09-10`, `RF-09-11`, `RN-09-01`)

#### Scenario: Admin despublica com motivo

- **WHEN** um Admin despublica trilha publicada informando o motivo
- **THEN** o núcleo grava a situação despublicada com motivo, autor, papel e momento

#### Scenario: Despublicação sem motivo é recusada

- **WHEN** um Admin despublica sem informar motivo
- **THEN** o núcleo responde 422 e a trilha segue publicada

#### Scenario: Mestre não despublica

- **WHEN** o Mestre autor pede a despublicação da própria trilha
- **THEN** o núcleo responde 403 e a trilha segue publicada

#### Scenario: O Mestre autor lê o motivo

- **WHEN** o Mestre autor consulta as trilhas dele depois de uma despublicação
- **THEN** o motivo registrado vem junto da trilha despublicada

#### Scenario: O percurso já realizado permanece

- **WHEN** uma trilha com resultados e presenças já gravados é despublicada
- **THEN** nenhum resultado, presença ou ponto é alterado ou removido

#### Scenario: Trilha em rascunho não é despublicável

- **WHEN** um Admin pede a despublicação de trilha em rascunho
- **THEN** o núcleo responde 422 e a situação permanece rascunho

### Requirement: O Mestre autor republica a trilha despublicada pelas mesmas travas

O núcleo SHALL aceitar do **Mestre autor** a publicação de trilha na situação
**despublicada**, conferindo as **mesmas três travas** da primeira publicação, sem aprovação
de Admin. A republicação SHALL limpar o motivo da despublicação e gravar a nova procedência da
situação. (`RF-09-05`, `RF-09-11`, `RN-09-01`, decisão do fundador de 2026-08-22)

#### Scenario: Autor republica a trilha corrigida

- **WHEN** o Mestre autor publica trilha despublicada que atende às três travas
- **THEN** o núcleo grava a situação publicada e o motivo da despublicação deixa de acompanhá-la

#### Scenario: A republicação confere as travas de novo

- **WHEN** o Mestre autor publica trilha despublicada de que a culminância foi removida
- **THEN** o núcleo responde 422 e a trilha segue despublicada

#### Scenario: Trilha já publicada não republica

- **WHEN** o Mestre autor pede a publicação de trilha que já está publicada
- **THEN** o núcleo responde 422 e a situação permanece publicada

### Requirement: A missão é ordenada dentro da trilha e declara dificuldade

O núcleo SHALL manter a missão pertencente a **exatamente uma** trilha, com **posição** na
sequência e **nível de dificuldade** declarado pelo Mestre autor. A dificuldade NEVER SHALL
derivar da idade do Guerreiro(a): a progressão é por dificuldade, e a faixa de 6 a 16 anos não
entra no cálculo. (`RF-01-20`, documento 99 §6 invariante 2, 02 §3, 11 §2.2)

#### Scenario: Missão criada com posição e dificuldade

- **WHEN** o Mestre autor cria uma missão informando a trilha, a posição e a dificuldade
- **THEN** o núcleo grava a missão naquela posição da sequência

#### Scenario: Missão sem trilha é recusada

- **WHEN** chega uma missão sem trilha
- **THEN** o núcleo responde 422 indicando o campo em falta e nada é gravado

#### Scenario: A idade não determina a dificuldade

- **WHEN** se procura no núcleo um caminho que derive a dificuldade da missão da idade do
  Guerreiro(a)
- **THEN** nenhum existe: a dificuldade é declarada pelo Mestre autor e nada mais

### Requirement: A missão é declarada obrigatória ou opcional

O núcleo SHALL exigir, em cada missão, a declaração de **obrigatória** ou **opcional**. A
distinção SHALL ficar disponível para o percurso do nível, em que só a obrigatória entra no
denominador; a conta dos níveis é de outra fatia, e aqui nasce o dado de que ela depende.
(`RF-01-20`, documento 99 §6 invariante 18, 02 §3, 11 §§2.2, 6)

#### Scenario: Missão declarada obrigatória

- **WHEN** o Mestre autor declara uma missão como obrigatória
- **THEN** o núcleo grava a declaração e a missão fica distinguível das opcionais

#### Scenario: Missão sem a declaração é recusada

- **WHEN** chega uma missão sem a declaração de obrigatória ou opcional
- **THEN** o núcleo responde 422 indicando o campo em falta e nada é gravado

### Requirement: A trilha abre com uma missão de sondagem

O núcleo SHALL aceitar **no máximo uma** missão de sondagem por trilha, e ela SHALL ocupar a
**primeira posição** da sequência. A sondagem mede de onde a turma parte e NEVER SHALL definir
nível. A recusa de **publicar** trilha sem sondagem é `RF-09-82`, da aplicação que publica: uma
trilha em rascunho SHALL poder existir sem ela. (`RF-01-20`, documento 99 §6 invariante 5, 02 §3,
11 §2.2)

#### Scenario: Sondagem na primeira posição

- **WHEN** o Mestre autor marca como sondagem a missão que ocupa a primeira posição da trilha
- **THEN** o núcleo aceita a marcação

#### Scenario: Segunda sondagem na mesma trilha é recusada

- **WHEN** o Mestre autor marca como sondagem uma segunda missão da mesma trilha
- **THEN** o núcleo responde 422 e a sondagem existente permanece

#### Scenario: Sondagem fora da primeira posição é recusada

- **WHEN** o Mestre autor marca como sondagem uma missão que não ocupa a primeira posição
- **THEN** o núcleo responde 422 e nada é gravado

#### Scenario: Rascunho existe sem sondagem

- **WHEN** o Mestre autor cria uma trilha em rascunho e ainda não declarou a missão de sondagem
- **THEN** o núcleo aceita a trilha, porque a trava é conferida na publicação

### Requirement: A missão declara título, etapa do ciclo e cadência de retomada

O núcleo SHALL manter, em cada missão, o **título** declarado pelo Mestre autor, a **etapa do
ciclo** a que ela pertence — abertura, desenvolvimento, marcos ou fechamento — e a **cadência
de retomada**, que SHALL ser opcional: missão sem retomada declarada é válida. Missão sem
título SHALL ser recusada com **422**. A etapa do ciclo SHALL ser fechada nos quatro valores do
documento 11 §2.4; a cadência é declarada pelo Mestre e NEVER SHALL ser imposta pelo núcleo.
(`RF-09-02`, `RF-09-03`, `RF-09-83`, `RF-09-101`, PRD-09 §8, 11 §§2.2, 2.4)

#### Scenario: Missão criada com título e etapa

- **WHEN** o Mestre autor cria uma missão informando título e a etapa do ciclo dela
- **THEN** o núcleo grava os dois na missão

#### Scenario: Missão sem título é recusada

- **WHEN** chega uma missão sem título
- **THEN** o núcleo responde 422 indicando o campo em falta e nada é gravado

#### Scenario: Etapa fora dos quatro valores é recusada

- **WHEN** chega uma missão cuja etapa do ciclo não é abertura, desenvolvimento, marcos nem
  fechamento
- **THEN** o núcleo responde 422 e nada é gravado

#### Scenario: Missão sem retomada é aceita

- **WHEN** o Mestre autor cria uma missão sem declarar cadência de retomada
- **THEN** o núcleo a aceita, e a missão fica sem retomada declarada

#### Scenario: A cadência declarada depois substitui a anterior

- **WHEN** o Mestre autor declara a cadência de retomada de uma missão que já tinha uma
- **THEN** o núcleo grava a nova cadência no lugar da anterior

### Requirement: O Mestre alcança a própria autoria por porta HTTP

O núcleo SHALL expor a criação de trilha, a de missão e a declaração da cadência de retomada a
**persona em sessão**, aplicando as mesmas recusas da regra: poder obrigatório e de natureza de
Guerreiro(a), posse do Mestre autor, sondagem única e na primeira posição, e declaração de
obrigatória ou opcional. A escrita por Mestre que não é o autor SHALL responder **403**;
chamada sem persona em sessão SHALL ser recusada. (`RF-09-01`, `RF-09-02`, `RF-09-81`,
`RF-01-16`, PRD-09 §9)

#### Scenario: Mestre cria a trilha pela porta

- **WHEN** um Mestre em sessão envia nome, objetivo, área do conhecimento e um poder de
  Guerreiro(a)
- **THEN** o núcleo grava a trilha em rascunho, com ele como autor, e a devolve

#### Scenario: Trilha em poder que não é de Guerreiro(a) é recusada

- **WHEN** chega uma trilha vinculada ao Poder Sustentador
- **THEN** o núcleo responde 422 e nada é gravado

#### Scenario: Missão em trilha alheia é recusada

- **WHEN** um Mestre que não é o autor envia missão para a trilha
- **THEN** o núcleo responde 403 e a trilha permanece como estava

#### Scenario: Chamada sem persona em sessão é recusada

- **WHEN** a criação de trilha é chamada sem credencial de persona
- **THEN** o núcleo recusa a chamada e nenhuma trilha é gravada

### Requirement: O Mestre lê as próprias trilhas, rascunhos inclusive

O núcleo SHALL expor ao Mestre em sessão as trilhas de que ele é **autor**, com a situação de
cada uma, incluindo as em rascunho. A leitura NEVER SHALL trazer rascunho de outro Mestre e
NEVER SHALL exigir filtro por comunidade, porque a trilha é bem comum da plataforma.
(`RF-09-04`, `RN-01-42`, PRD-09 §9)

Cada missão devolvida por essa leitura SHALL trazer o **desafio de desbloqueio** que ela tem
declarado: o **tipo**, o **enunciado** quando for prático e, quando for quiz, as **perguntas
vigentes** na ordem declarada, cada uma com o seu identificador, o enunciado, as quatro
alternativas, **qual delas é a correta** e a **referência da imagem** que ela tem. Missão sem
desafio declarado SHALL vir sem desafio, de modo distinto do quiz sem pergunta. Esta é a
leitura do desafio pelo Mestre autor de que trata `desbloqueio-da-missao`, e é o que permite
ao autor **reabrir e corrigir** o que declarou sem reenviar arquivo nem reescrever o quiz.
(`RF-09-26`, `RF-09-118`, `RF-09-119`)

A alternativa correta e a referência da imagem NEVER SHALL sair por leitura que alcance o
Guerreiro(a) ou qualquer persona que não seja o Mestre autor da trilha: esta leitura é
exclusiva do autor e é por isso que as carrega. A única exceção é a alternativa correta das
perguntas da **sondagem**, que a leitura da missão no percurso do Guerreiro(a) traz para o
retorno por pergunta; a do desafio de desbloqueio segue só aqui. (`RF-09-118`, `RF-05-89`,
`RN-05-57`)

Cada missão devolvida por essa leitura SHALL trazer também o **conteúdo** que ela tem
declarado — texto, imagem, link externo, vídeo e arquivo de apoio —, na ordem disposta pelo
Mestre, com o tipo, a referência e o tamanho de cada um que tem arquivo, e a autoria e a fonte
declaradas. Conteúdo sem envio confirmado SHALL vir sem referência de arquivo, do mesmo modo
que a leitura pública já trata. Missão sem conteúdo declarado SHALL vir com lista vazia, nunca
com erro. (`RF-09-14`, `RF-09-15`, `RF-09-24`)

Cada missão devolvida por essa leitura SHALL trazer também a **bibliografia** que ela tem
declarada — título, capítulo e o exemplar tombado apontado, quando houver. Missão sem
bibliografia declarada SHALL vir com lista vazia, nunca com erro. Esta leitura é a do Mestre
autor sobre a própria trilha, rascunho ou despublicada inclusive — diferente da leitura
pública, que só serve trilha publicada. (`RF-09-21`)

Cada trilha devolvida por essa leitura SHALL trazer também a **culminância** que ela tem
declarada — descrição da criação original esperada, modalidade e critério de validação.
Trilha sem culminância declarada SHALL vir com a culminância **nula**, de modo distinto de
não vir campo algum, e NEVER SHALL responder erro por isso. É esta leitura que permite ao
Mestre autor **reabrir e corrigir** a culminância sem redigitá-la, e é dela que a aplicação
tira o que ainda falta para publicar. (`RF-09-29`, `RF-09-30`, `RF-09-06`)

#### Scenario: O Mestre lê os próprios rascunhos

- **WHEN** um Mestre em sessão consulta as trilhas dele
- **THEN** o núcleo devolve as trilhas de que ele é autor, rascunhos inclusive, com a situação
  de cada uma

#### Scenario: Rascunho de outro Mestre não sai na leitura

- **WHEN** um Mestre em sessão consulta as trilhas dele e outro Mestre tem trilha em rascunho
- **THEN** a trilha do outro Mestre não é devolvida

#### Scenario: A leitura não exige comunidade

- **WHEN** a consulta chega sem parâmetro de comunidade
- **THEN** o núcleo responde normalmente, sem exigir o filtro

#### Scenario: A leitura devolve o quiz declarado, com a alternativa correta

- **WHEN** o Mestre autor consulta as trilhas dele e uma missão tem quiz de três perguntas
- **THEN** a missão vem com as três perguntas na ordem declarada, cada uma com o seu
  identificador, as quatro alternativas e a indicação de qual é a correta

#### Scenario: A leitura devolve a referência da imagem de cada pergunta

- **WHEN** o Mestre autor consulta as trilhas dele e uma pergunta do quiz tem imagem anexada
- **THEN** aquela pergunta vem com a referência da imagem, e a pergunta sem imagem vem sem
  referência

#### Scenario: A pergunta substituída não volta na leitura

- **WHEN** o Mestre autor substituiu o quiz de uma missão e consulta as trilhas dele
- **THEN** a missão traz apenas as perguntas vigentes, e nenhuma das substituídas

#### Scenario: A leitura devolve o enunciado do desafio prático

- **WHEN** o Mestre autor consulta as trilhas dele e uma missão tem desafio prático declarado
- **THEN** a missão vem com o tipo prático e o enunciado declarado, sem perguntas

#### Scenario: Missão sem desafio vem sem desafio

- **WHEN** o Mestre autor consulta as trilhas dele e uma missão nunca teve desafio declarado
- **THEN** a missão vem sem desafio de desbloqueio, distinguível de um quiz sem pergunta

#### Scenario: A leitura devolve o conteúdo já gravado da missão

- **WHEN** o Mestre autor consulta as trilhas dele e uma missão tem texto, imagem e vídeo
  declarados
- **THEN** a missão vem com os três conteúdos, na ordem declarada, cada um com o tipo, a
  referência de arquivo quando houver, a autoria e a fonte

#### Scenario: A leitura devolve o conteúdo de trilha em rascunho

- **WHEN** o Mestre autor consulta as trilhas dele e uma trilha em rascunho tem missão com
  conteúdo já gravado
- **THEN** a missão vem com o conteúdo, ainda que a trilha nunca tenha sido publicada

#### Scenario: Conteúdo sem envio confirmado vem sem referência de arquivo

- **WHEN** o Mestre autor consulta as trilhas dele e uma missão tem conteúdo de vídeo cujo
  envio ainda não foi confirmado
- **THEN** aquele conteúdo vem sem referência de arquivo, e nenhuma referência quebrada é
  devolvida

#### Scenario: Missão sem conteúdo vem com lista vazia

- **WHEN** o Mestre autor consulta as trilhas dele e uma missão nunca teve conteúdo declarado
- **THEN** a missão vem com a lista de conteúdo vazia, e nenhum erro é respondido

#### Scenario: A leitura devolve a bibliografia já declarada

- **WHEN** o Mestre autor consulta as trilhas dele e uma missão tem duas entradas de
  bibliografia declaradas, uma vinculada a exemplar e outra não
- **THEN** a missão vem com as duas entradas, cada uma com título e capítulo, e a vinculada
  com o exemplar apontado

#### Scenario: Missão sem bibliografia vem com lista vazia

- **WHEN** o Mestre autor consulta as trilhas dele e uma missão nunca teve bibliografia
  declarada
- **THEN** a missão vem com a lista de bibliografia vazia, e nenhum erro é respondido

#### Scenario: A leitura devolve a culminância já declarada

- **WHEN** o Mestre autor consulta as trilhas dele e uma delas tem culminância declarada
- **THEN** aquela trilha vem com a descrição, a modalidade e o critério de validação gravados

#### Scenario: Trilha sem culminância vem com culminância nula

- **WHEN** o Mestre autor consulta as trilhas dele e uma delas nunca teve culminância
  declarada
- **THEN** aquela trilha vem com a culminância nula, e nenhum erro é respondido

#### Scenario: A culminância volta em trilha ainda em rascunho

- **WHEN** o Mestre autor declarou a culminância de uma trilha em rascunho e a consulta em
  sessão nova
- **THEN** a culminância vem na leitura, ainda que a trilha nunca tenha sido publicada

### Requirement: O Mestre duplica trilha existente como ponto de partida de outra

O núcleo SHALL permitir que um **Mestre** duplique uma trilha do catálogo, criando uma trilha
**nova em rascunho** cujo **autor é quem duplicou** — mesmo quando a origem é de outro Mestre,
porque a trilha publicada é **bem comum** da plataforma, sob licença CC BY-SA.

A cópia SHALL trazer o poder, a área do conhecimento, o objetivo, as **missões** com a ordem,
o título, a dificuldade, a obrigatoriedade, a natureza de sondagem, a etapa do ciclo, a cadência
de retomada e o desafio de desbloqueio de cada uma — **com todas as perguntas do quiz**, na
ordem em que o autor da origem as declarou, e com a **imagem** de cada pergunta, pela
referência, sem copiar bytes —, e as **atividades** de cada missão com modalidade, formato e
natureza. O nome SHALL vir marcado como cópia, para que as duas não se confundam na lista do
Mestre.

A cópia NEVER SHALL trazer o que é **fato de pessoa** nem o que é lastro da origem: inscrição,
desbloqueio, submissão de desbloqueio, resultado, criação original, entrega, recompensa de
marco, registro de coleta e auditoria ficam **todos** com a trilha de origem. A trilha de
origem NEVER SHALL ser alterada pela duplicação, e a nova SHALL nascer **sem versão publicada**
e sem percurso algum. Duplicar trilha em **rascunho** de outro Mestre SHALL ser recusado com
**403**: rascunho é visível apenas ao autor. Persona que não é Mestre SHALL ser recusada com
**403**. (`RF-09-13`, `RF-09-04`, `RF-09-119`, `RN-09-05`, documento 03 §11)

#### Scenario: Mestre duplica trilha publicada de outro autor

- **WHEN** um Mestre duplica uma trilha publicada escrita por outro Mestre
- **THEN** o núcleo cria uma trilha nova em rascunho, com ele como autor, trazendo as missões e
  as atividades da origem

#### Scenario: A cópia traz as perguntas do quiz de cada missão

- **WHEN** um Mestre duplica uma trilha cujas missões têm quiz de desbloqueio com várias
  perguntas
- **THEN** cada missão da cópia nasce com as mesmas perguntas, alternativas e corretas, na
  mesma ordem

#### Scenario: A cópia traz a imagem das perguntas

- **WHEN** um Mestre duplica uma trilha cujas perguntas de quiz têm imagem
- **THEN** as perguntas da cópia apontam as mesmas imagens, e nenhum byte é copiado

#### Scenario: A cópia não traz percurso nem fato de pessoa

- **WHEN** a trilha de origem tem inscritos, desbloqueios, resultados e recompensas de marco
  declaradas
- **THEN** a trilha nova nasce sem inscrição, sem desbloqueio, sem submissão de desbloqueio, sem
  resultado e sem recompensa de marco alguma

#### Scenario: A origem não é alterada

- **WHEN** um Mestre duplica uma trilha
- **THEN** a trilha de origem permanece exatamente como estava, com a mesma situação, o mesmo
  autor e o mesmo percurso

#### Scenario: A cópia nasce em rascunho

- **WHEN** um Mestre duplica uma trilha publicada
- **THEN** a trilha nova consta em rascunho, visível apenas a ele, e não aparece na consulta
  pública

#### Scenario: Rascunho de outro Mestre não se duplica

- **WHEN** um Mestre tenta duplicar uma trilha em rascunho de outro Mestre
- **THEN** o núcleo responde 403 e nada é criado

#### Scenario: Quem não é Mestre não duplica

- **WHEN** uma persona que não é Mestre pede a duplicação de uma trilha
- **THEN** o núcleo responde 403 e nada é criado

### Requirement: O Mestre autor corrige a missão que já criou

O núcleo SHALL aceitar do **Mestre autor da trilha** a correção de uma missão já gravada,
alcançando **título**, **nível de dificuldade**, **obrigatoriedade**, **etapa do ciclo** e
**sondagem**, em **qualquer situação da trilha** — rascunho, publicada ou despublicada. Campo
ausente na correção SHALL permanecer como estava. A **posição** NEVER SHALL mudar pela
correção: ela muda só pelo movimento.

As recusas da criação SHALL valer na correção: título vazio, obrigatoriedade nula e etapa fora
dos quatro valores do documento 11 §2.4 SHALL responder **422**; marcar como sondagem missão
que não ocupa a primeira posição, ou uma segunda missão da mesma trilha, SHALL responder
**422**. A correção NEVER SHALL alterar desbloqueio, submissão, produção, Resultado, nível ou
ponto já gravados. Mestre que não é o autor e Admin SHALL receber **403**. (`RF-09-136`,
`RN-09-56`, `RN-09-57`, invariante 2)

#### Scenario: O Mestre autor corrige o título

- **WHEN** o Mestre autor corrige o título de uma missão da própria trilha
- **THEN** o núcleo grava o título corrigido, e a missão segue na mesma posição

#### Scenario: A correção alcança a trilha publicada

- **WHEN** o Mestre autor corrige a dificuldade, a obrigatoriedade e a etapa de uma missão de
  trilha publicada
- **THEN** o núcleo grava a correção, e a trilha permanece publicada

#### Scenario: O que o Guerreiro(a) já fez não é tocado

- **WHEN** o Mestre autor torna obrigatória uma missão opcional que um Guerreiro(a) já
  desbloqueou
- **THEN** o núcleo grava a correção, e o desbloqueio e o nível já certificados permanecem

#### Scenario: Correção sem título é recusada

- **WHEN** o Mestre autor corrige a missão deixando o título vazio
- **THEN** o núcleo responde 422 indicando o campo e nada é alterado

#### Scenario: Etapa fora dos quatro valores é recusada na correção

- **WHEN** chega uma correção cuja etapa do ciclo não é abertura, desenvolvimento, marcos nem
  fechamento
- **THEN** o núcleo responde 422 e nada é alterado

#### Scenario: Sondagem fora da primeira posição é recusada na correção

- **WHEN** o Mestre autor marca como sondagem, pela correção, a missão da terceira posição
- **THEN** o núcleo responde 422 e nada é alterado

#### Scenario: Segunda sondagem é recusada na correção

- **WHEN** o Mestre autor marca como sondagem uma missão de trilha que já tem sondagem
- **THEN** o núcleo responde 422 e a sondagem existente permanece

#### Scenario: A posição não muda pela correção

- **WHEN** chega uma correção que informa a posição
- **THEN** o núcleo responde 422 e nada é alterado

#### Scenario: Outro Mestre é recusado

- **WHEN** um Mestre que não é o autor corrige a missão
- **THEN** o núcleo responde 403 e a missão permanece como estava

### Requirement: O Mestre autor move a missão na sequência da trilha

O núcleo SHALL aceitar do **Mestre autor da trilha** o movimento de uma missão **para cima** ou
**para baixo**, em qualquer situação da trilha. O movimento SHALL trocar a posição da missão com
a da **vizinha** na sequência — a missão de posição imediatamente anterior ou seguinte — e
NEVER SHALL alterar a posição de nenhuma outra missão. Direção que não é cima nem baixo SHALL
responder **422**; mover a primeira para cima ou a última para baixo SHALL responder **422** sem
alterar nada.

A sondagem SHALL permanecer na primeira posição: movê-la para baixo, ou mover para cima a
missão que está logo depois dela, SHALL responder **422** sem alterar nada. O movimento NEVER
SHALL alterar desbloqueio ou outro fato gravado do Guerreiro(a). Mestre que não é o autor e
Admin SHALL receber **403**. (`RF-09-137`, `RN-09-56`, `RN-09-57`, invariante 5)

#### Scenario: O Mestre autor sobe uma missão

- **WHEN** o Mestre autor sobe a missão da terceira posição
- **THEN** ela passa à segunda posição, a que estava na segunda passa à terceira, e as demais
  ficam onde estavam

#### Scenario: O movimento alcança a trilha publicada

- **WHEN** o Mestre autor desce uma missão de trilha publicada
- **THEN** o núcleo grava as duas posições trocadas, e a trilha permanece publicada

#### Scenario: A primeira não sobe

- **WHEN** o Mestre autor sobe a missão da primeira posição de trilha sem sondagem
- **THEN** o núcleo responde 422 e nada é alterado

#### Scenario: A última não desce

- **WHEN** o Mestre autor desce a missão da última posição
- **THEN** o núcleo responde 422 e nada é alterado

#### Scenario: A sondagem não desce

- **WHEN** o Mestre autor desce a missão de sondagem
- **THEN** o núcleo responde 422 dizendo que a sondagem abre a trilha, e nada é alterado

#### Scenario: Nenhuma missão sobe para o lugar da sondagem

- **WHEN** o Mestre autor sobe a missão que está logo depois da sondagem
- **THEN** o núcleo responde 422 e nada é alterado

#### Scenario: O desbloqueio já gravado permanece

- **WHEN** o Mestre autor move uma missão que um Guerreiro(a) já desbloqueou
- **THEN** o desbloqueio dela permanece gravado

#### Scenario: Direção inválida é recusada

- **WHEN** chega um movimento com direção que não é cima nem baixo
- **THEN** o núcleo responde 422 e nada é alterado

### Requirement: A correção que tira a sondagem da trilha publicada a despublica

Quando a correção desmarca a sondagem de missão de trilha **publicada**, o núcleo SHALL aceitar
a correção e, na mesma transação, SHALL passar a trilha a **despublicada**, gravando o **Mestre
autor** como autor da situação, o papel dele, o momento e um **motivo gerado pelo núcleo** que
nomeia a missão e a trava que ficou faltando. A resposta da correção SHALL dizer a situação e o
motivo resultantes. Correção de trilha em rascunho ou despublicada NEVER SHALL mudar a
situação dela, e a despublicação NEVER SHALL alterar fato gravado do Guerreiro(a). O Mestre
autor SHALL republicar pela rota e pelas travas de sempre. (`RN-09-59`, `RF-09-136`,
`RF-09-11`, invariante 5)

#### Scenario: Desmarcar a sondagem de trilha publicada despublica

- **WHEN** o Mestre autor desmarca a sondagem da missão da primeira posição de trilha publicada
- **THEN** o núcleo grava a correção, a trilha passa a despublicada com o Mestre como autor da
  situação, e o motivo nomeia a missão e a sondagem que falta

#### Scenario: A resposta diz que a trilha saiu do ar

- **WHEN** a correção despublica a trilha
- **THEN** a resposta traz a situação despublicada e o motivo gerado

#### Scenario: Rascunho não muda de situação

- **WHEN** o Mestre autor desmarca a sondagem de trilha em rascunho
- **THEN** o núcleo grava a correção e a trilha segue em rascunho

#### Scenario: Correção que não quebra trava não despublica

- **WHEN** o Mestre autor corrige o título de missão de trilha publicada
- **THEN** a trilha permanece publicada

#### Scenario: O autor republica depois de corrigir

- **WHEN** o Mestre autor volta a marcar a sondagem e publica a trilha despublicada pela
  correção
- **THEN** o núcleo publica a trilha e o motivo deixa de acompanhá-la

### Requirement: A missão declara os materiais da aula, como lista de nomes

O núcleo SHALL aceitar, na **criação** (`POST /v1/trilhas/{id}/missoes`) e na **correção**
(`PATCH /v1/missoes/{id}`) da missão, o campo `materiais`: a lista dos **nomes** do que a aula da
missão pede, na ordem em que o Mestre os declarou. Cada nome SHALL ser gravado sem os espaços
das pontas; nome vazio ou só de espaços SHALL ser recusado com **422**, apontando o campo. A
lista é **opcional**: missão criada sem ela SHALL nascer com a lista **vazia**, e a correção que
manda lista vazia SHALL apagar os materiais declarados. Na correção, `materiais` ausente SHALL
conservar o gravado, e `materiais` nulo SHALL ser recusado com **422**, como os demais campos.

A correção dos materiais SHALL seguir a **autoria estrita** da correção da missão — o Admin
recebe **403** — e SHALL valer em **qualquer situação** da trilha, publicada inclusive. Os
materiais NEVER SHALL ser trava de publicação nem SHALL mudar a situação da trilha.
(`RF-09-140`, `RN-09-61`, `RN-09-56`, documento 11 §2.2)

A leitura da autoria (`GET /v1/trilhas/minhas`) e as respostas da criação e da correção SHALL
devolver `materiais`. A **duplicação** da trilha SHALL copiar os materiais de cada missão.
(`RF-09-140`, `RF-09-13`)

#### Scenario: Missão criada com materiais

- **WHEN** o Mestre autor cria uma missão com `materiais` igual a `[" cola ", "jumpers"]`
- **THEN** o núcleo grava `["cola", "jumpers"]` e os devolve na resposta

#### Scenario: Missão criada sem materiais

- **WHEN** o Mestre autor cria uma missão sem o campo `materiais`
- **THEN** a missão nasce com a lista vazia

#### Scenario: Nome vazio é recusado

- **WHEN** o Mestre autor manda `materiais` com um item só de espaços
- **THEN** o núcleo responde **422** apontando o campo `materiais`, e nada é gravado

#### Scenario: A correção substitui a lista

- **WHEN** o Mestre autor corrige uma missão de trilha publicada mandando só `materiais`
- **THEN** a lista gravada é substituída, os demais campos ficam como estavam e a trilha segue
  publicada

#### Scenario: Lista vazia apaga os materiais

- **WHEN** o Mestre autor corrige a missão com `materiais` igual a `[]`
- **THEN** a missão fica sem materiais

#### Scenario: Admin não corrige os materiais

- **WHEN** um Admin corrige os materiais de uma missão
- **THEN** o núcleo responde **403**

#### Scenario: Materiais não travam a publicação

- **WHEN** o Mestre autor publica trilha cujas missões não declaram materiais
- **THEN** a publicação confere só as travas que já existiam

#### Scenario: A duplicação copia os materiais

- **WHEN** um Mestre duplica uma trilha cuja missão declara `["papel", "cola"]`
- **THEN** a missão correspondente da cópia declara `["papel", "cola"]`

### Requirement: O Mestre autor exclui a missão, carimbando-a

O núcleo SHALL aceitar do **Mestre autor da trilha** a exclusão de uma missão, em **qualquer
situação da trilha**, **carimbando-a**: ela SHALL sair de toda leitura de autoria e de
execução e SHALL permanecer guardada, porque fatos do Guerreiro(a) a apontam. Outro Mestre e o
**Admin** SHALL receber **403**; missão inexistente ou já excluída SHALL responder **404**.
(`RF-09-138`, `RN-09-56`, `RN-09-58`)

#### Scenario: A missão excluída sai da trilha do Mestre e da pública

- **WHEN** o Mestre autor exclui uma missão
- **THEN** ela deixa de aparecer na leitura da trilha do Mestre e na leitura pública da trilha

#### Scenario: A exclusão alcança a trilha publicada

- **WHEN** o Mestre autor exclui uma missão comum de trilha publicada que segue com sondagem e
  desafio de coleta em outras missões
- **THEN** o núcleo carimba a missão, e a trilha permanece publicada

#### Scenario: Os fatos que apontam a missão ficam guardados

- **WHEN** o Mestre autor exclui uma missão que já tem desbloqueio cumprido, submissão e
  produção de Guerreiros(as)
- **THEN** os desbloqueios, submissões, produções e os pontos creditados permanecem como
  estavam

#### Scenario: Admin não exclui missão

- **WHEN** um Admin exclui uma missão
- **THEN** o núcleo responde **403** e nada é alterado

#### Scenario: Mestre que não é o autor é recusado

- **WHEN** um Mestre que não é o autor da trilha exclui uma missão dela
- **THEN** o núcleo responde **403** e nada é alterado

#### Scenario: Missão já excluída não se exclui de novo

- **WHEN** o Mestre autor exclui uma missão já carimbada
- **THEN** o núcleo responde **404**

### Requirement: As missões seguintes à excluída sobem uma posição

Na mesma operação da exclusão, cada missão **vigente** de posição maior que a da excluída SHALL
subir **uma** posição; as anteriores SHALL ficar como estavam. A resposta SHALL trazer as
missões cuja posição mudou, a situação da trilha e o motivo da situação. (`RN-09-58`)

#### Scenario: As seguintes sobem e as anteriores ficam

- **WHEN** o Mestre autor exclui a missão da posição 2 de uma trilha com missões nas posições
  1, 2, 3 e 4
- **THEN** as missões das posições 3 e 4 passam às posições 2 e 3, e a da posição 1 fica onde
  estava

#### Scenario: A posição liberada volta a ser usável

- **WHEN** o Mestre autor exclui a última missão da trilha e cria uma missão nova na posição
  que ela ocupava
- **THEN** o núcleo aceita a missão nova

### Requirement: A missão excluída não recebe escrita de autoria

Toda escrita de autoria que parte de uma missão carimbada — correção, movimento, conteúdo,
bibliografia, atividade, desafio de desbloqueio e suas perguntas, desafio de coleta, recompensa
de marco, desafio extra, etiqueta ODS e cadência de retomada — SHALL responder **404**, como
missão inexistente. (`RN-09-58`)

#### Scenario: Conteúdo novo em missão excluída é recusado

- **WHEN** o Mestre autor cria um conteúdo numa missão que já excluiu
- **THEN** o núcleo responde **404** e nada é gravado

#### Scenario: Missão excluída não se move

- **WHEN** o Mestre autor move para cima uma missão que já excluiu
- **THEN** o núcleo responde **404**

### Requirement: Sondagem, sequência e travas contam só as missões vigentes

A unicidade de posição na trilha, a unicidade da sondagem, a vizinha do movimento, as travas
de publicação, a cobertura ODS da trilha e a duplicação da trilha SHALL considerar só as
missões **vigentes**; a carimbada NEVER SHALL contar. (`RN-09-58`, `RF-09-06`, `RF-09-07`)

#### Scenario: Sondagem excluída deixa a trilha declarar outra

- **WHEN** o Mestre autor exclui a sondagem e declara outra missão como sondagem na primeira
  posição
- **THEN** o núcleo aceita a nova sondagem

#### Scenario: Desafio de coleta de missão excluída não satisfaz a trava

- **WHEN** o Mestre autor publica uma trilha em rascunho cujo único desafio de coleta está numa
  missão excluída
- **THEN** o núcleo recusa a publicação nomeando a trava do desafio de coleta

#### Scenario: A duplicação não copia missão excluída

- **WHEN** um Mestre duplica uma trilha que tem uma missão excluída
- **THEN** a trilha nova não traz a missão excluída nem o que pertencia a ela

### Requirement: A exclusão que tira trava da trilha publicada a despublica

A exclusão que deixa trilha **publicada** sem sondagem ou sem desafio de coleta SHALL ser
aceita e SHALL **despublicar** a trilha no mesmo ato, com o **Mestre autor** como autor da
situação e motivo gerado pelo núcleo que nomeia a missão excluída e a trava que falta. Trilha
publicada cujas travas seguem cumpridas NEVER SHALL ser despublicada pela exclusão; trilha em
rascunho ou despublicada NEVER SHALL mudar de situação. (`RN-09-59`)

#### Scenario: Excluir a sondagem despublica

- **WHEN** o Mestre autor exclui a sondagem de uma trilha publicada
- **THEN** a trilha passa a despublicada, o autor da situação é o Mestre e o motivo nomeia a
  missão excluída e a missão de sondagem como trava

#### Scenario: Excluir a missão do único desafio de coleta despublica

- **WHEN** o Mestre autor exclui, numa trilha publicada, a única missão que tem desafio de
  coleta
- **THEN** a trilha passa a despublicada e o motivo nomeia o desafio de coleta como trava

#### Scenario: Trilha em rascunho não muda de situação

- **WHEN** o Mestre autor exclui a sondagem de uma trilha em rascunho
- **THEN** o núcleo carimba a missão e a trilha segue em rascunho
