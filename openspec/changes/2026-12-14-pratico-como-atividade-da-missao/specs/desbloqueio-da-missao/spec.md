## ADDED Requirements

### Requirement: O desafio prático é a marca numa atividade da missão

O núcleo SHALL registrar o desafio prático como **marca numa atividade da missão**, feita pelo
**Mestre autor**: **uma por missão**, e a missão marcada NEVER SHALL ter quiz. Marcar atividade de
outra missão, atividade avulsa ou atividade carimbada SHALL ser recusado com **422**. Atividade
de modalidade **em equipe** ou **em equipe com familiar** só SHALL receber a marca no formato
**presencial**, e a correção que a levaria ao on-line enquanto marcada SHALL ser recusada com
**422** (`RN-09-70`). A remoção da atividade marcada SHALL desfazer a marca, e a missão fica sem
desafio declarado.

Missão com o prático declarado **antes desta regra**, sem atividade marcada, **migra à mão**
(`RN-09-69`): até o Mestre autor marcar a atividade, a declaração do Guerreiro(a) e o julgamento
daquele prático SHALL ser recusados com **422** e o motivo; nada é migrado automaticamente, a
declaração que aguardava permanece guardada e passa a ser julgável depois da marca. (`RF-09-26`,
`RF-09-155`, decisão do fundador de 2026-12-14)

#### Scenario: O Mestre autor marca a atividade como prático

- **WHEN** o Mestre autor marca uma atividade da missão como prático, com forma, critério e
  título curto
- **THEN** o núcleo grava a marca, e a leitura do desafio traz o título e a descrição da
  atividade como enunciado

#### Scenario: Segunda marca na mesma missão substitui a primeira

- **WHEN** o Mestre autor marca outra atividade da mesma missão como prático
- **THEN** a marca passa para a atividade nova, e a missão segue com um prático só

#### Scenario: Atividade em equipe on-line não recebe a marca

- **WHEN** o Mestre autor marca como prático uma atividade em equipe de formato on-line
- **THEN** o núcleo responde **422** e nada é gravado

#### Scenario: Prático antigo sem marca não é julgado

- **WHEN** o Mestre autor julga a declaração de um prático declarado antes desta regra, sem
  atividade marcada
- **THEN** o núcleo responde **422** dizendo que a atividade do prático precisa ser marcada, e a
  declaração segue aguardando

### Requirement: A declaração do prático em equipe vale pela equipe da aula

No prático cuja atividade marcada é **em equipe**, a declaração SHALL ser feita **uma vez** pela
**equipe da aula**, pelo aparelho da equipe, e SHALL valer para **cada integrante com presença
vigente naquela aula**: o núcleo SHALL gravar o desbloqueio aguardando julgamento de cada um, com
a mesma comprovação, sem duplicar a mídia. A declaração individual de prático em equipe SHALL ser
recusada com **422**, e a da equipe em prático individual também (`RN-04-43`).

O Mestre autor SHALL julgar a declaração da equipe **uma vez**, e o julgamento SHALL valer para
todos os integrantes declarados: cumprido, cada um tem a missão seguinte aberta, o **Resultado**
da atividade gravado, a **comprovação no seu acervo** e o **kit** que o prático apresenta aberto à
customização; a recompensa de marco segue a regra de cada um. (`RF-09-156`, `RF-04-85`,
`RF-05-105`, decisão do fundador de 2026-12-14)

#### Scenario: A equipe declara uma vez e vale para os presentes

- **WHEN** um integrante entrega, pelo aparelho de uma equipe de quatro com três presentes, a
  comprovação do prático em equipe
- **THEN** o núcleo grava a declaração dos três presentes, com a mesma comprovação, e nenhuma do
  ausente

#### Scenario: Um julgamento abre a missão de cada integrante

- **WHEN** o Mestre autor julga que a equipe cumpriu
- **THEN** cada integrante declarado tem a missão seguinte aberta, o Resultado gravado, a
  comprovação no acervo e o kit aberto à customização

#### Scenario: Prático em equipe não se declara sozinho

- **WHEN** um Guerreiro(a) declara, pelo próprio percurso, o prático de atividade em equipe
- **THEN** o núcleo responde **422** dizendo que a entrega é da equipe da aula

### Requirement: O julgamento fora da tela da aula grava o Resultado na aula de referência

Julgado na bancada, fora da tela da aula, o Resultado do prático cumprido SHALL ficar na **aula
em andamento da comunidade** do Guerreiro(a) ou, fora do encontro, na **imediatamente anterior**
— a mesma referência da entrega da recompensa do prático. Comunidade sem aula alguma SHALL ter o
julgamento recusado com **422** e o motivo. A declaração da equipe já traz a aula dela, e é nela
que o Resultado fica. (`RN-09-71`, decisão do fundador de 2026-12-14)

#### Scenario: Julgado em casa, o Resultado fica na aula anterior

- **WHEN** o Mestre autor julga na bancada, entre dois encontros, que o Guerreiro(a) cumpriu o
  prático entregue pela App 05
- **THEN** o núcleo grava o Resultado na aula imediatamente anterior da comunidade dele

#### Scenario: Sem aula na comunidade, o julgamento é recusado

- **WHEN** o Mestre autor julga como cumprido o prático de Guerreiro(a) cuja comunidade nunca
  teve aula
- **THEN** o núcleo responde **422** com o motivo, e nada é gravado

## MODIFIED Requirements

### Requirement: O Mestre autor declara o desafio de desbloqueio da missão

O núcleo SHALL registrar, para uma missão, o **desafio de desbloqueio** que abre a missão
seguinte, na forma de **quiz** ou de **desafio prático**, declarado pelo **Mestre autor da
trilha** a que a missão pertence. Persona que não é o Mestre autor SHALL ser recusada com
**403**. Declarar de novo o desafio de uma missão que já o tem SHALL **substituir** o
anterior, com as perguntas dele, como a cadência de retomada já faz. A substituição NEVER SHALL
apagar pergunta que alguma submissão já respondeu, nem falhar por causa dela: a pergunta
substituída **sai da leitura do desafio** e permanece guardada, para que o registro da
tentativa siga apontando o que o Guerreiro(a) respondeu (`RN-05-47`). Missão **sem** desafio de
desbloqueio declarado SHALL permanecer válida: o desafio não é trava de publicação da trilha.

A declaração do desafio inteiro SHALL **conviver** com a gravação de cada pergunta
isoladamente, sem substituí-la nem ser substituída por ela: é a declaração que fixa o **tipo**
do desafio, o que o **prático** declara — a **atividade da missão marcada como prático**, forma
de comprovação aceita, critério de aceite, título curto e kit — e a **ordem** das perguntas do
quiz, e é a gravação por pergunta que
acrescenta, corrige e remove uma delas sem tocar nas demais (`RF-09-120`, `RF-09-129` a
`RF-09-131`, decisão do fundador de 2026-09-12). O enunciado do prático SHALL ser o **título e a
descrição da atividade marcada**, nunca um texto declarado à parte (`RF-09-155`, decisão do
fundador de 2026-12-14).

No **quiz**, o desafio SHALL trazer **uma ou mais perguntas**, sem limite de quantidade, cada
uma com o seu enunciado, **quatro alternativas** e a indicação de qual é a correta; a **ordem**
declarada pelo Mestre autor SHALL ser preservada na leitura. Quiz declarado **sem nenhuma
pergunta** SHALL ser recusado com **422**. (`RF-09-26`, `RF-09-118`, `RN-09-43`)

A leitura do desafio pelo **Mestre autor** SHALL trazer, em cada pergunta, o **identificador**
dela e a **referência da imagem** que ela tem, e a declaração SHALL **aceitá-la de volta**: a
pergunta que volta com a referência **conserva a imagem**, e a que a omite nasce **sem imagem**
— é assim que o Mestre a remove. Substituir as perguntas NEVER SHALL, por si, obrigar o Mestre
a reenviar arquivo que ele já enviou. A referência que volta SHALL ser conferida contra as
imagens das perguntas **daquela mesma missão**: referência de qualquer outra origem SHALL ser
recusada com **422**, e NEVER SHALL alcançar arquivo de outra trilha, de outro Mestre ou de
fora do desafio. (`RF-09-119`, decisão do fundador de 2026-09-11)

O corpo da declaração SHALL aceitar, em cada pergunta, **apenas** os campos do contrato —
enunciado, alternativas, alternativa correta e referência da imagem. O **identificador** que a
leitura devolve é endereço da pergunta, não campo declarável: mandá-lo de volta no corpo SHALL
ser recusado, e a recusa SHALL chegar ao Mestre **com o motivo**, nunca como falha genérica.

#### Scenario: Mestre autor declara o desafio da sua missão

- **WHEN** o Mestre autor da trilha declara o desafio de desbloqueio de uma missão dela, como
  quiz ou marcando uma atividade dela como prático
- **THEN** o núcleo grava o desafio vinculado àquela missão

#### Scenario: O quiz aceita quantas perguntas o Mestre declarar

- **WHEN** o Mestre autor declara um quiz com doze perguntas, cada uma com quatro alternativas
  e a correta indicada
- **THEN** o núcleo grava as doze, na ordem declarada

#### Scenario: Quiz sem pergunta é recusado

- **WHEN** o Mestre autor declara um desafio em forma de quiz sem nenhuma pergunta
- **THEN** o núcleo responde 422 e nada é gravado

#### Scenario: Quem não é o autor não declara

- **WHEN** um Mestre que não é o autor da trilha tenta declarar o desafio de uma missão dela
- **THEN** o núcleo responde 403 e nada é gravado

#### Scenario: Declarar de novo substitui o desafio anterior

- **WHEN** o Mestre autor declara o desafio de uma missão que já tinha um
- **THEN** o núcleo substitui o desafio anterior e as perguntas dele, sem criar um segundo

#### Scenario: Redeclarar depois de alguém ter respondido não falha

- **WHEN** o Mestre autor declara de novo o desafio de uma missão cujo quiz Guerreiros e
  Guerreiras já responderam
- **THEN** o núcleo grava as perguntas novas, a leitura do desafio traz só elas, e nenhuma
  submissão já gravada é apagada ou alterada

#### Scenario: Redeclarar com a referência de volta conserva a imagem

- **WHEN** o Mestre autor corrige o enunciado de uma pergunta com imagem e declara o desafio de
  novo, devolvendo a referência daquela imagem
- **THEN** a pergunta gravada conserva a imagem, sem que nenhum byte seja reenviado

#### Scenario: Redeclarar sem a referência remove a imagem

- **WHEN** o Mestre autor declara o desafio de novo omitindo a referência da imagem de uma
  pergunta
- **THEN** a pergunta gravada fica sem imagem

#### Scenario: Referência de outra origem é recusada

- **WHEN** a declaração traz, numa pergunta, referência que não é de imagem de pergunta daquela
  missão
- **THEN** o núcleo responde **422** e nada é gravado

#### Scenario: O identificador da pergunta não volta no corpo da declaração

- **WHEN** o cliente declara o desafio devolvendo, em cada pergunta, o identificador que a
  leitura lhe deu
- **THEN** o núcleo recusa o corpo por campo fora do contrato, e o Mestre lê na tela o motivo
  da recusa

#### Scenario: A declaração e a gravação por pergunta convivem

- **WHEN** o Mestre autor declara o desafio inteiro de uma missão cujo quiz vinha sendo gravado
  pergunta a pergunta
- **THEN** a declaração substitui o conjunto, como já fazia, e as gravações por pergunta
  seguintes atuam sobre as perguntas que ela deixou

#### Scenario: Missão sem desafio continua válida

- **WHEN** uma trilha é publicada com missão que não declarou desafio de desbloqueio
- **THEN** a publicação segue pelas travas que já existem, sem exigir o desafio

### Requirement: O desbloqueio é fato do Guerreiro(a) na trilha

O núcleo SHALL registrar a **submissão do desafio de desbloqueio pelo Guerreiro(a)**, e o
desbloqueio resultante SHALL ser fato **dele na trilha** — nunca da equipe, e nunca derivado do
desbloqueio de um colega. A única via coletiva é o **prático em equipe**, cujo cumpriu vale para
**cada integrante presente** na aula, e ainda assim o desbloqueio SHALL ser gravado por
Guerreiro(a) (`RF-09-156`). Só o Guerreiro(a) **inscrito** naquela trilha SHALL submeter:
submissão sem inscrição SHALL ser recusada com **422**. No desafio em forma de **quiz**, a
submissão SHALL trazer a resposta de **todas as perguntas de uma vez**, e o núcleo SHALL
aferi-la pela **proporção de acertos**: **passa quem acerta ao menos 60%** das perguntas do
quiz. Passando, o núcleo SHALL marcar a missão como desbloqueada por ele **na mesma operação**,
de modo que a missão seguinte abra em seguida sem nenhum outro ato. A devolutiva SHALL dizer
**quantas perguntas ele acertou** e de quantas. Não passando, o Guerreiro(a) SHALL poder
**submeter de novo, sem limite de tentativas**, e NEVER SHALL ser eliminado, bloqueado ou
penalizado por isso.

O desbloqueio por **quiz** NEVER SHALL creditar ponto por si: o núcleo o afere sozinho, e dele
não nasce crédito algum. O desbloqueio por **desafio prático** também NEVER SHALL creditar por
si: o ponto é o do **Resultado** da atividade marcada, gravado no julgamento que diz cumpriu — a
entrega que o Mestre ainda não julgou NEVER SHALL creditar. (`RF-05-13`, `RF-05-14`,
`RF-05-89`, `RN-09-68`, `RN-05-06`, `RN-05-20`, `RN-05-45`, documento 11 §§2.2 e 5)

#### Scenario: Passar no quiz desbloqueia a missão para quem submeteu

- **WHEN** o Guerreiro(a) inscrito submete o quiz respondendo a todas as perguntas e acerta ao
  menos 60% delas
- **THEN** o núcleo marca a missão como desbloqueada **por ele**, e a seguinte passa a estar
  aberta para ele na mesma operação

#### Scenario: Acertar menos de 60% não desbloqueia

- **WHEN** o Guerreiro(a) submete um quiz de dez perguntas e acerta cinco
- **THEN** a missão segue travada, e a devolutiva diz que ele acertou cinco de dez

#### Scenario: O desbloqueio de um não desbloqueia os colegas

- **WHEN** um integrante da equipe passa no quiz de desbloqueio, ou cumpre um prático
  individual, de uma missão
- **THEN** o percurso dos demais Guerreiros e Guerreiras permanece como estava

#### Scenario: Não passar permite repetir sem punição

- **WHEN** o Guerreiro(a) submete o desafio e não passa, no quiz ou no julgamento do prático
- **THEN** o núcleo registra a tentativa, a missão segue travada e ele pode submeter de novo,
  sem limite e sem perder nada

#### Scenario: Submissão sem inscrição é recusada

- **WHEN** um Guerreiro(a) não inscrito na trilha submete o desafio de uma missão dela
- **THEN** o núcleo responde 422 e nada é gravado

#### Scenario: Desbloqueio não credita ponto

- **WHEN** o Guerreiro(a) passa no desafio de desbloqueio em forma de quiz
- **THEN** nenhum ponto é creditado por esse ato, e o saldo dele não muda

#### Scenario: A declaração do prático ainda não julgada não credita ponto

- **WHEN** o Guerreiro(a) declara que cumpriu o prático e o Mestre autor ainda não julgou
- **THEN** nenhum ponto é creditado, e o saldo dele só muda quando o julgamento disser que
  cumpriu

### Requirement: O desafio prático é julgado pelo Mestre autor

No desafio em forma de **desafio prático**, o núcleo NEVER SHALL aferir a submissão sozinho: o
Guerreiro(a) — ou a equipe da aula, no prático em equipe — SHALL **declarar que cumpriu**,
**entregando a comprovação** na forma aceita ou declarando que a entrega ao Mestre no encontro,
e o **Mestre autor da trilha** SHALL **julgar**. Julgar é **lançar o Resultado da atividade
marcada**: o julgamento que diz cumpriu SHALL trazer o **desfecho** — realizada, com mérito ou
mérito extra por auxílio aos colegas —, sob pena de **422** (`RF-09-117`, `RF-09-133`).

O julgamento SHALL ter **dois vereditos**, declarados no mesmo ato e independentes em
significado:

- **cumpriu** — o Guerreiro(a) fez o que o desafio pedia. Cumprido, o núcleo SHALL marcar a
  missão como desbloqueada por aquele Guerreiro(a), abrindo a seguinte para ele, e SHALL gravar
  o **Resultado** da atividade marcada com o desfecho e a comprovação como comprovante, na mesma
  transação; o ponto é o da tabela da atividade (`RN-09-68`). Não cumprido, nada se grava como
  Resultado. Não cumprido, o Guerreiro(a) SHALL poder entregar de novo,
  sem limite e sem punição.
- **publicável** — aquela entrega pode ir à **vitrine pública**. O publicável SHALL ficar
  gravado e NEVER SHALL, por si, abrir missão, creditar ponto ou alterar o percurso: ele é
  insumo do portão público, que exige também a autorização de divulgação do responsável
  (documento 02 §4).

Um veredito NEVER SHALL ser derivado do outro: cumprir sem ser publicável SHALL ser um
julgamento válido, e é para isso que os dois campos existem — com um só, o Mestre teria de
reprovar quem cumpriu e enquadrou mal, ou publicar o que não se pode publicar.

O julgamento SHALL ser **único** por par Guerreiro(a)–missão enquanto a entrega não for
refeita: julgar de novo uma declaração já julgada SHALL ser recusado com **422**. Persona que
não é o Mestre autor SHALL ser recusada com **403**. Enquanto o Mestre não julgar, o percurso
SHALL exibir a missão como **aguardando o Mestre**, nunca como reprovada. (`RF-05-13`,
`RF-05-14`, `RF-05-91`, `RF-09-26`, `RF-09-133`, `RN-05-06`, `RN-05-51`, `RN-09-52`, decisão do
fundador em 2026-08-27, ampliada em 2026-11-03 e recortada em 2026-11-04)

#### Scenario: O Mestre autor julga o prático e a missão desbloqueia

- **WHEN** o Guerreiro(a) declara ter cumprido o desafio prático e o Mestre autor julga que
  cumpriu
- **THEN** o núcleo marca a missão como desbloqueada por ele, abre a seguinte para ele e grava o
  Resultado da atividade marcada com o desfecho declarado

#### Scenario: Cumpriu sem desfecho é recusado

- **WHEN** o Mestre autor julga que o Guerreiro(a) cumpriu sem declarar o desfecho
- **THEN** o núcleo responde **422** nomeando o desfecho, e nada é gravado

#### Scenario: Cumpriu sem ser publicável é julgamento válido

- **WHEN** o Mestre autor julga que o Guerreiro(a) cumpriu, mas que a entrega não é publicável
- **THEN** a missão desbloqueia, o Resultado da atividade é gravado e a entrega fica gravada
  como não publicável

#### Scenario: Publicável fica gravado e não abre missão por si

- **WHEN** o Mestre autor marca uma entrega como publicável
- **THEN** o veredito fica gravado naquela declaração, e nenhum percurso, ponto ou nível muda
  por causa dele

#### Scenario: Enquanto o Mestre não julga, nada é reprovado

- **WHEN** o Guerreiro(a) declarou ter cumprido o desafio prático e o Mestre ainda não julgou
- **THEN** o percurso exibe a missão como aguardando o Mestre, e ela segue travada sem
  reprovação

#### Scenario: Quem não é o autor não julga

- **WHEN** um Mestre que não é o autor da trilha tenta julgar o desafio prático de uma missão
  dela
- **THEN** o núcleo responde 403 e nada é gravado

#### Scenario: Julgado como não passou, o Guerreiro(a) declara de novo

- **WHEN** o Mestre autor julga que o Guerreiro(a) não cumpriu o desafio prático
- **THEN** a missão segue travada e ele pode entregar de novo, sem limite e sem punição

#### Scenario: Julgar de novo o que já foi julgado é recusado

- **WHEN** o Mestre autor julga uma declaração que ele já julgou, sem que o Guerreiro(a) tenha
  entregado de novo
- **THEN** o núcleo responde **422** e o julgamento gravado permanece como estava

### Requirement: O prático pendente da missão excluída segue julgável

A comprovação do prático que aguardava julgamento quando a missão foi excluída SHALL seguir na
fila de entregas do Mestre autor e SHALL ser julgada como antes, com os mesmos efeitos de
pontos e de recompensa. Recompensa de marco a entregar e desafio extra da missão carimbada
SHALL seguir visíveis ao Mestre. (`RN-09-60`)

#### Scenario: A entrega pendente segue na fila

- **WHEN** o Mestre autor exclui uma missão com comprovação de prático aguardando julgamento
- **THEN** a comprovação segue na fila de entregas a julgar do Mestre

#### Scenario: O julgamento que cumpriu credita os pontos

- **WHEN** o Mestre autor julga como cumprido o prático pendente de uma missão excluída
- **THEN** o núcleo grava o veredito e o Resultado da atividade marcada, como em missão vigente

## REMOVED Requirements

### Requirement: O julgamento que cumpriu credita 5 pontos regulares

**Reason**: O mesmo ato pontuava duas vezes — o Resultado e os 5 do prático. Decisão do fundador
de 2026-12-14: vale a tabela da atividade (`RN-09-68`), e saem `RF-09-135` e `RN-09-55`.

**Migration**: O ponto do prático cumprido é o do Resultado da atividade marcada, gravado no
julgamento ("O desafio prático é julgado pelo Mestre autor"). O crédito já lançado permanece.
