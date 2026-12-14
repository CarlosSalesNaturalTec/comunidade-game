# PRD-09 — App 09: Área do Mestre (autoria e operação)

## 1. Identificação

| Campo            | Valor                                                                  |
| ---------------- | ---------------------------------------------------------------------- |
| PRD              | PRD-09                                                                 |
| Aplicação        | App 09 — Área do Mestre                                                |
| Onda             | 3                                                                      |
| Situação         | aprovado                                                               |
| Versão e data    | v12 — 2026-12-14                                                       |
| Depende de       | PRD-01                                                                 |
| Documentos-fonte | 02 §§1–4, 03 §§1, 11, 04 §1, 05 §§3, 5, 6, 06, 07, 11 §§2, 4, 5, 7, 15 |

## 2. Contexto e objetivo

A App 09 é a bancada de trabalho de quem ensina. É aqui que a trilha nasce — missões,
conteúdo, bibliografia, desafios, coleta e culminância — e é daqui que o Mestre conduz o que é
dele: as suas turmas, os seus lançamentos, as suas necessidades de recurso. A fronteira com a
App 03 é simples e não se negocia: **a gestão cadastra, aprova e opera o dia; o Mestre cria e
lança o que é seu**.

Sem esta aplicação não existe conteúdo a percorrer. A Área do Guerreiro(a) (PRD-05) guia o
Guerreiro(a) por uma trilha que precisa ter sido escrita antes, e as trilhas 1 e 2 do Ciclo 01
— Robô Educa e Batalha de Laser — são o teste do modelo de autoria: se a ferramenta modela
essas duas, modela as demais.

O modelo é **agnóstico de área do conhecimento** e essa é a exigência mais dura deste PRD.
Nenhum campo, nenhuma tela e nenhum fluxo pode pressupor que o Mestre entenda de tecnologia:
ele pode ser de humanas, de artes, de esporte ou de cultura, e precisa publicar uma trilha
inteira sem escrever uma linha de código.

## 3. Escopo

### 3.1 Dentro do escopo

- **Autoria da trilha**: criação, missões em sequência com dificuldade gradual, cada uma
  declarada **obrigatória ou opcional**, paginação pelas etapas do ciclo e publicação pelo
  próprio Mestre.
- **Missão de sondagem** que abre a trilha, como terceira trava de publicação.
- **Retomada por revisão espaçada**, com a cadência declarada pelo Mestre em cada missão.
- **Etiqueta ODS da trilha**, declarada pelo Mestre: **opcional no Ciclo 01, obrigatória a
  partir do Ciclo 02** — basta um objetivo para a trilha inteira, e etiquetar missão a missão
  segue opcional.
- **Atividades de cada missão**, com modalidade (individual ou em equipe) e formato
  (presencial ou on-line) declarados pelo Mestre.
- **Recompensa de cada marco** — desbloqueio de missão, etapa, batalha ou culminância —, com
  lastro exigido antes da publicação e entrega confirmada pelo Mestre.
- **Catálogo avulso** da comunidade: cadastro do item, tipo de recurso, estoque e retirada, sem
  homologação de Admin, com lastro exigido antes de publicar. O **preço vem da tabela de
  referência** da gestão — o Mestre não o define.
- **Acompanhamento das trocas** feitas na comunidade do Mestre.
- **Conteúdo da missão**: texto formatado com imagens, link externo, upload de vídeo e de
  arquivo hospedados pela plataforma, e bibliografia de apoio por missão.
- **Desafios**: desbloqueio da missão, desafio de coleta de dados reais e culminância com a
  criação original — os dois últimos como **trava de publicação**.
- **Validação da criação original** entregue pelo Guerreiro(a) ou pela equipe, com autoria
  creditada e badge de autoria.
- **Auditoria por amostragem** dos registros de coleta das próprias trilhas.
- **Credencial do sensor de temperatura**: lista das séries do desafio, emissão na série do
  Guerreiro(a) e entrega do arquivo de configuração do sensor preenchido.
- **Banco de perguntas do Quiz ao Vivo**, cadastrado aqui; a partida é conduzida na App 03.
- **Minhas turmas**: lançamento de atividades realizadas, presenças, resultados, méritos e
  pontuação negativa das aulas que o Mestre ministra.
- **Validação pedagógica dos desafios extras** propostos por Apoiadores para as suas trilhas, e
  dos propostos por outro Mestre.
- **Proposta de desafio extra** do próprio Mestre, presencial ou on-line, custeada por absorção
  dele ou por saldo já existente na plataforma. Quando ele é o autor da trilha, a validação
  pedagógica é dispensada; a aprovação de Admin continua exigida.
- **Necessidades de recurso** das suas atividades, aporte por absorção e acompanhamento do
  ressarcimento.
- **Aprovação das solicitações de novo local** dos Guerreiros e Guerreiras das suas trilhas.
- **Cadastro do responsável** que se apresentou no encontro e vínculo com Guerreiros e
  Guerreiras já cadastrados.
- **Artefatos comprobatórios** da habilidade do Mestre, que alimentam a sua página na vitrine.
- **Registro de propostas** de evolução da plataforma, na fila única da gestão.

### 3.2 Fora do escopo

- **Disciplinas e conteúdo do apoio escolar** (`RF-09-77` a `RF-09-79`) — entram a partir do
  Ciclo 02, junto com o assistente da App 05 que os consome (documento 03 §§7, 11). O
  assistente de trilhas da App 01 não depende deles: o corpus dele é o conteúdo da missão.
- **Cadastro de Mestre e de qualquer outra persona além do responsável** — segue exclusivo de
  Admin, na App 03.
- **Condução da partida do Quiz ao Vivo** — acontece na App 03, com o banco cadastrado aqui.
- **Aprovação final do desafio extra** — é ato privativo de Admin (PRD-02), inclusive quando
  quem propõe é o Mestre.
- **Execução da troca** por recompensa avulsa — é presencial, no App 01 (PRD-04). Aqui o Mestre
  cadastra o catálogo e acompanha o que foi trocado.
- **Homologação do item ofertado por Apoiador** — é de Admin; o cadastro direto vale só para o
  Mestre.
- **Criação de Comunidade Virtual e cadastro de locais** — são de Admin (PRD-08 e PRD-02).
- **Telas do Guerreiro(a)**: percorrer a trilha, responder ao quiz e registrar coleta são da
  App 05 (PRD-05).
- **Regras de pontuação, cadência e valoração**: normatizadas nos documentos 11, 02 e 04 e
  detalhadas nos PRD-08 e PRD-07.
- **Notificação por e-mail**: no Ciclo 01 todo retorno acontece dentro da plataforma.
- **Trilhas de ciclo futuro** — Rima, Capoeira, Redes, PNED/BNCC e Soft Skills: o modelo as
  comporta, o Ciclo 01 não as inclui.
- **Curadoria pedagógica prévia**: não existe aprovação antes da publicação; o que existe é
  auditoria posterior do Admin.
- **Geração de conteúdo por IA**: a aplicação monta estrutura e aponta lacunas; quem escreve o
  conteúdo da missão é o Mestre, autor creditado na licença.
- **Leitura da produção do Guerreiro(a)**: acontece nas Apps 05 e 01 (PRD-05 e PRD-04); aqui o
  Mestre apenas lança o resultado.

## 4. Personas e permissões

| Persona      | O que faz nesta aplicação                                                               | O que não pode fazer                                                    |
| ------------ | --------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| Mestre       | Cria e publica trilhas, cadastra perguntas, lança o que é seu, valida, absorve e propõe | Lançar atividade de outro Mestre; cadastrar persona além do responsável |
| Admin        | Audita por amostragem trilhas e corpus de apoio escolar, e despublica com motivo        | Editar a trilha de um Mestre, ou cadastrar conteúdo de apoio escolar    |
| Guerreiro(a) | Nada: não acessa esta aplicação                                                         | Entrar                                                                  |
| Visitante    | Nada: a aplicação é inteiramente autenticada                                            | Acessar qualquer tela                                                   |

O Mestre entra por login social, como todo adulto. O que ele vê é sempre recortado pelo que é
dele: as suas trilhas, as suas turmas, as suas necessidades e as solicitações dos Guerreiros e
Guerreiras que percorrem as suas trilhas.

## 5. Jornadas principais

### 5.1 Escrever e publicar uma trilha

1. O Mestre cria a trilha, vincula a um **poder** do catálogo do ciclo e declara a área do
   conhecimento. A trilha nasce em **rascunho**, visível só para ele.
2. Cria a **missão de sondagem** que abre a trilha: o quiz que mede de onde a turma parte.
3. Acrescenta as demais **missões** em sequência, cada uma com o seu nível de dificuldade e
   declarada **obrigatória ou opcional**.
4. Em cada missão, monta o conteúdo, a bibliografia de apoio e o **desafio de desbloqueio**.
5. Cria as **atividades daquela missão**, declarando de cada uma a **modalidade** (individual ou
   em equipe) e o **formato** (presencial ou on-line) — uma desplugada e um Quiz ao Vivo são
   presenciais; um quiz entre encontros é on-line. Toda atividade pede **produção** do
   Guerreiro(a): escrever, falar ou construir.
6. Declara, quando quiser, a **cadência de retomada** daquela missão e a **recompensa** que o
   desbloqueio dela libera.
7. Cria ao menos um **desafio de coleta**, declarando o que se mede, com que cadência e por
   quanto tempo.
8. Define a **culminância**: o que a criação original precisa ser, se é individual ou de
   equipe, e o critério com que será validada.
9. **Pagina a trilha** pelas etapas do ciclo — abertura, desenvolvimento, marcos e fechamento —
   e declara **qual marco concede qual recompensa**: desbloqueio de missão, conclusão de etapa,
   batalha ou culminância. Recompensa sem lastro registrado não vai ao ar com a trilha.
10. Manda publicar. A aplicação confere as três travas da trilha: **sem missão de sondagem, sem
    desafio de coleta e sem culminância com criação original não publica**, dizendo em
    linguagem simples o que falta. **A partir do Ciclo 02 soma-se a quarta**: trilha sem ao
    menos uma etiqueta ODS não publica.
11. Passando, a trilha vai ao ar **na hora, sem aprovação de ninguém**, declarando a licença
    **CC BY-SA** e o crédito do Mestre autor.
12. Depois, um Admin audita por amostragem. Encontrando problema, **despublica com motivo
    registrado**, e o Mestre vê o motivo e corrige — a trilha volta a rascunho, e o que a turma
    já percorreu não se perde.

### 5.2 Montar o conteúdo de uma missão

1. O Mestre escreve o conteúdo em texto formatado, com imagens, sem digitar código.
2. Se o material está em vídeo, ele **envia o arquivo** (até 200 MB) ou **cola o link** de um
   vídeo já hospedado fora.
3. Anexa arquivos de apoio — PDF, imagem ou áudio — de até 20 MB por missão.
4. Caindo a rede no meio do envio, o upload **retoma de onde parou**; nada recomeça do zero.
5. Passando do limite, a aplicação recusa dizendo o tamanho do arquivo e o limite, sem jargão.
6. Vincula à missão o **título e o capítulo** do acervo que apoiam aquele conteúdo, e a
   aplicação mostra ao Guerreiro(a) se há exemplar disponível no ponto de apoio dele, creditando
   o Apoiador que forneceu o material.
7. Usando conteúdo de terceiros, registra a fonte e a autorização de uso.
8. O armazenamento consumido é lançado como recurso de _cloud_ no livro-razão.

### 5.3 Validar a criação original da culminância

1. Concluída a trilha, o Guerreiro(a) ou a equipe apresenta a **criação original**.
2. O Mestre autor confere contra o critério que ele mesmo declarou na culminância.
3. Validando, credita a **autoria** — individual ou de equipe, com o papel de cada integrante —
   e libera o **badge de autoria**.
4. A criação passa a integrar o portfólio do Guerreiro(a); **a exposição pública só acontece se
   o responsável tiver autorizado a divulgação**.
5. Recusando, registra o motivo, e a criação volta para ajuste sem perder a autoria.

### 5.4 Cadastrar o banco de perguntas do Quiz ao Vivo

1. O Mestre cadastra a pergunta em **múltipla escolha, com quatro alternativas** e uma correta.
2. Vincula a pergunta à trilha e à missão a que ela se refere.
3. **Não há tempo por pergunta**: o ritmo é de quem conduz a partida.
4. A aplicação recusa pergunta sem as quatro alternativas ou sem a correta declarada.
5. Na aula, o próprio Mestre — ou um Admin — abre a partida pela App 03 com esse banco.

### 5.5 Conduzir as minhas turmas

1. O Mestre abre **Minhas atividades** e vê apenas as suas turmas e as atividades on-line que
   propôs; as **presenciais** do encontro e os **presentes** aparecem ao abrir a aula.
2. Na tela da aula, lança o resultado de uma atividade sua, um Guerreiro(a) por envio: escolhe
   a atividade, digita o nick e anexa o **comprovante** do que ele produziu.
3. Atribui o resultado: **realizada**, **com mérito** ou **mérito extra por auxílio aos
   colegas** — e, se a atividade é a marcada como prático e ele ainda não a cumpriu, o
   lançamento é o julgamento.
4. Registra a presença do seu encontro e ajusta o que o App 01 não capturou.
5. Alcançado um **marco** com recompensa declarada, a entrega aparece como pendência do
   Mestre e a baixa vai para o livro-razão quando ele confirma. Se o marco é o prático que ele
   mesmo julga, aprovar já é entregar, havendo lastro e sendo ele da comunidade do
   Guerreiro(a).
6. Havendo má conduta, lança a **pontuação negativa** com o motivo — efetivada na hora, sem
   revisão de Admin, porque quem estava na sala é quem viu o que aconteceu.
7. Lançamento não se edita: correção é **ajuste** que referencia o original, e tudo entra na
   trilha de auditoria com autor, papel, data e hora.

### 5.6 Validar o desafio extra de um Apoiador

1. O Apoiador propõe, na App 08, um desafio extra vinculado a uma trilha do Mestre.
2. O Mestre recebe a proposta e faz a **validação pedagógica**: aprova com parecer ou recusa
   com motivo.
3. Recusado, o desafio **não chega** à aprovação do Admin.
4. Validado, segue para o Admin, que aprova exigindo o lastro da recompensa registrado.

### 5.7 Cobrir uma necessidade de recurso e acompanhar o ressarcimento

1. A aula agendada sem lastro e a recompensa de marco que a comunidade ainda não tem publicam a
   **necessidade**, que aparece para o Mestre em moedas da plataforma.
2. Da própria necessidade, o Mestre **assume o aporte por absorção** em um ato de confirmação.
3. O aporte nasce em nome dele, marcado como **ressarcível**; sendo a necessidade de aula, ela
   é confirmada sem intervenção de Admin.
4. O Mestre acompanha a situação do que absorveu. Havendo receita destinada, ele envia a chave
   PIX **por e-mail ao Admin** — a plataforma não guarda dado bancário, apenas o comprovante da
   transferência.

### 5.8 Tratar as solicitações dos Guerreiros e Guerreiras e propor melhorias

1. **Solicitação de novo local** vinda da App 05, para uma trilha do Mestre, aparece com alerta
   enquanto está em aberto; ele aprova, criando o local, ou recusa com motivo.
2. Pela amostra de auditoria, ele confere registros de coleta das suas trilhas e **invalida com
   motivo** o que não se sustenta — o registro nasce válido, a auditoria é posterior.
3. O Mestre **registra propostas** de evolução da plataforma, na mesma fila única que recebe as
   sugestões das Apps 05, 07 e 08, e acompanha o status.
4. Cadastra o **responsável** que se apresentou pessoalmente no encontro, vincula os Guerreiros
   e Guerreiras já cadastrados com o grau de parentesco e, sem conta Google, cria a credencial
   provisória.

## 6. Requisitos funcionais

### 6.1 Autoria e publicação da trilha

| ID          | Requisito                                                                                                                                                                                                       | Prioridade |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| `RF-09-01`  | Mestre cria trilha vinculada a um poder do catálogo, com nome, objetivo e área do conhecimento                                                                                                                  | essencial  |
| `RF-09-02`  | Mestre ordena as missões em sequência, com nível de dificuldade declarado em cada uma                                                                                                                           | essencial  |
| `RF-09-03`  | Mestre pagina a trilha pelas etapas do ciclo: abertura, desenvolvimento, marcos e fechamento                                                                                                                    | essencial  |
| `RF-09-04`  | Trilha em rascunho é visível apenas ao Mestre autor                                                                                                                                                             | essencial  |
| `RF-09-05`  | Mestre publica ou republica a própria trilha, em rascunho ou despublicada, sem aprovação prévia de Admin ou de outro Mestre                                                                                     | essencial  |
| `RF-09-06`  | Aplicação recusa publicar trilha sem ao menos um desafio de coleta de dados reais                                                                                                                               | essencial  |
| `RF-09-07`  | Aplicação recusa publicar trilha sem culminância com criação original prevista                                                                                                                                  | essencial  |
| `RF-09-08`  | Recusa de publicação diz, em linguagem simples, exatamente o que falta                                                                                                                                          | essencial  |
| `RF-09-09`  | Publicação declara a licença CC BY-SA do conteúdo e credita o Mestre autor                                                                                                                                      | essencial  |
| `RF-09-10`  | Admin despublica trilha auditada com motivo registrado, e o Mestre autor vê o motivo                                                                                                                            | essencial  |
| `RF-09-11`  | Trilha despublicada volta a ser editável, como rascunho, preservando o percurso já realizado pelos Guerreiros — sem que o estado vire rascunho                                                                  | essencial  |
| `RF-09-12`  | Nenhum campo de autoria exige escrever código, HTML ou configuração técnica                                                                                                                                     | essencial  |
| `RF-09-13`  | Mestre duplica trilha existente como ponto de partida de uma nova                                                                                                                                               | desejável  |
| `RF-09-69`  | Mestre cria as atividades da missão, com modalidade e formato declarados em cada uma                                                                                                                            | essencial  |
| `RF-09-70`  | Aplicação recusa atividade de trilha sem missão, sem modalidade ou sem formato                                                                                                                                  | essencial  |
| `RF-09-71`  | Mestre declara qual missão da trilha concede qual recompensa, e em que quantidade — o único marco que o núcleo do Ciclo 01 verifica alcançado; o tipo de recurso precisa ter finalidade **recompensa** (PRD-07) | essencial  |
| `RF-09-72`  | Aplicação publica a trilha mesmo que o marco prometa recompensa sem lastro; a garantia acontece na entrega (PRD-07)                                                                                             | essencial  |
| `RF-09-80`  | Mestre declara cada missão como obrigatória ou opcional                                                                                                                                                         | essencial  |
| `RF-09-81`  | Mestre cria a missão de sondagem que abre a trilha, na forma de quiz                                                                                                                                            | essencial  |
| `RF-09-82`  | Aplicação recusa publicar trilha sem missão de sondagem                                                                                                                                                         | essencial  |
| `RF-09-83`  | Mestre declara a cadência de retomada de uma missão, e pode deixá-la sem retomada                                                                                                                               | essencial  |
| `RF-09-116` | O campo da cadência abre com 2, 7 e 21 dias do desbloqueio na missão sem cadência gravada, e o Mestre altera à vontade                                                                                          | essencial  |
| `RF-09-84`  | Mestre declara que o desbloqueio de uma missão libera recompensa, e em que quantidade, só com tipo de recurso de finalidade recompensa                                                                          | essencial  |
| `RF-09-92`  | Mestre etiqueta a trilha com os ODS que ela toca, escolhendo o objetivo e, se souber, a meta                                                                                                                    | essencial  |
| `RF-09-98`  | Mestre pode etiquetar uma missão à parte, quando ela tocar objetivo diferente do da trilha                                                                                                                      | essencial  |
| `RF-09-93`  | No Ciclo 01 a trilha publica com ou sem etiqueta ODS                                                                                                                                                            | essencial  |
| `RF-09-96`  | A partir do Ciclo 02, a aplicação recusa publicar trilha sem ao menos uma etiqueta ODS                                                                                                                          | essencial  |
| `RF-09-97`  | A recusa por falta de etiqueta diz em linguagem simples que falta o ODS da trilha                                                                                                                               | essencial  |
| `RF-09-94`  | Mestre vê, na sua trilha, a cobertura de ODS resultante do que etiquetou                                                                                                                                        | desejável  |
| `RF-09-127` | Mestre corrige a atividade da missão — título, descrição, modalidade, formato e produção esperada —, em qualquer situação da trilha                                                                             | essencial  |
| `RF-09-128` | Mestre remove atividade da missão, sabendo antes quantos fatos já apontam para ela                                                                                                                              | essencial  |
| `RF-09-136` | Mestre corrige a missão — título, nível de dificuldade, obrigatoriedade, etapa do ciclo e sondagem —, em qualquer situação da trilha                                                                            | essencial  |
| `RF-09-137` | Mestre move a missão para cima ou para baixo na sequência, trocando a posição com a vizinha, em qualquer situação da trilha                                                                                     | essencial  |
| `RF-09-138` | Mestre exclui missão da trilha, em qualquer situação dela                                                                                                                                                       | essencial  |
| `RF-09-139` | Antes de confirmar a correção ou a exclusão que despublica a trilha, a tela diz que ela sai do ar e qual trava fica faltando                                                                                    | essencial  |
| `RF-09-140` | Mestre declara, ao criar e ao corrigir a missão, os materiais necessários para a aula dela (cola, jumpers, papel)                                                                                               | essencial  |
| `RF-09-142` | Com mais de uma missão na etapa aberta, cada missão inteira se mostra e se oculta, e nasce oculta; sozinha, fica aberta                                                                                         | essencial  |

### 6.2 Consumo de modelo de IA

| ID         | Requisito                                                                              | Prioridade |
| ---------- | -------------------------------------------------------------------------------------- | ---------- |
| `RF-09-90` | Aplicação não mede nem lança o consumo do modelo; o custo entra pela fatura de _cloud_ | essencial  |

### 6.3 Conteúdo e bibliografia da missão

| ID          | Requisito                                                                                                              | Prioridade |
| ----------- | ---------------------------------------------------------------------------------------------------------------------- | ---------- |
| `RF-09-14`  | Mestre escreve o conteúdo da missão em texto formatado, com imagens                                                    | essencial  |
| `RF-09-15`  | Mestre inclui link para vídeo hospedado fora da plataforma                                                             | essencial  |
| `RF-09-16`  | Mestre envia vídeo de até 200 MB por missão, hospedado pela plataforma                                                 | essencial  |
| `RF-09-17`  | Mestre envia arquivo de apoio de até 20 MB por missão — PDF, imagem ou áudio                                           | essencial  |
| `RF-09-18`  | Aplicação recusa upload acima do limite informando tamanho e limite, sem jargão                                        | essencial  |
| `RF-09-115` | Upload aceita só MP4, WebM, JPG, PNG, WebP, MP3 e PDF, recusando o que estiver fora                                    | essencial  |
| `RF-09-19`  | Upload é retomável e sobrevive à queda de rede sem recomeçar do zero                                                   | essencial  |
| `RF-09-20`  | Aplicação não mede nem lança o armazenamento consumido; o custo entra pela fatura de _cloud_                           | essencial  |
| `RF-09-21`  | Mestre vincula à missão o título e o capítulo que apoiam o conteúdo, apontando opcionalmente o exemplar tombado        | essencial  |
| `RF-09-22`  | Bibliografia vinculada a exemplar tombado indica se há exemplar disponível no ponto de apoio                           | essencial  |
| `RF-09-23`  | Bibliografia vinculada a exemplar tombado credita o Apoiador que forneceu o material                                   | essencial  |
| `RF-09-24`  | Conteúdo de terceiros é registrado com a fonte, em campo de texto, sem anexo                                           | essencial  |
| `RF-09-25`  | Mestre pré-visualiza a missão como o Guerreiro(a) a verá, antes de publicar                                            | desejável  |
| `RF-09-123` | Mestre corrige o conteúdo já cadastrado da missão — corpo, endereço, autoria e fonte —, em qualquer situação da trilha | essencial  |
| `RF-09-124` | Mestre remove conteúdo já cadastrado da missão, e o arquivo enviado sai do armazenamento com ele                       | essencial  |
| `RF-09-125` | Mestre exibe, na tela de cadastro, o conteúdo de cada item da missão; o que tem arquivo é exibido sob demanda          | essencial  |
| `RF-09-126` | Mestre declara a ordem do conteúdo movendo-o na lista, para cima ou para baixo                                         | essencial  |

### 6.4 Desafios, coleta e culminância

| ID          | Requisito                                                                                                                                                                                                                                                                                                           | Prioridade |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| `RF-09-26`  | Mestre cria o desafio de desbloqueio da missão, na forma de quiz ou marcando como prático uma das atividades dela                                                                                                                                                                                                   | essencial  |
| `RF-09-27`  | Mestre cria desafio de coleta declarando o que se mede, a cadência, a vigência e a granularidade                                                                                                                                                                                                                    | essencial  |
| `RF-09-28`  | Desafio de coleta declara quantos registros pontuam por período de cadência                                                                                                                                                                                                                                         | essencial  |
| `RF-09-29`  | Mestre define a culminância: o que a criação original precisa ser e o critério de validação                                                                                                                                                                                                                         | essencial  |
| `RF-09-30`  | Culminância declara se a criação é individual ou de equipe                                                                                                                                                                                                                                                          | essencial  |
| `RF-09-31`  | Mestre valida a criação original entregue, creditando autoria e liberando o badge de autoria                                                                                                                                                                                                                        | essencial  |
| `RF-09-32`  | Criação de equipe registra o papel de cada integrante, com crédito individual preservado                                                                                                                                                                                                                            | essencial  |
| `RF-09-33`  | Criação validada só aparece no portfólio público se o responsável tiver autorizado a divulgação                                                                                                                                                                                                                     | essencial  |
| `RF-09-34`  | Mestre recusa a criação com motivo, devolvendo-a para ajuste sem perder a autoria                                                                                                                                                                                                                                   | essencial  |
| `RF-09-35`  | Mestre audita por amostragem semanal os registros de coleta e invalida com motivo                                                                                                                                                                                                                                   | essencial  |
| `RF-09-152` | Mestre autor do desafio de coleta emite, na série de um Guerreiro(a), a credencial de dispositivo do sensor de temperatura                                                                                                                                                                                          | essencial  |
| `RF-09-153` | A emissão entrega o arquivo de configuração do sensor preenchido — endereço do núcleo, chave do sensor, credencial, série, unidade e certificado raiz —, faltando só a rede Wi-Fi                                                                                                                                   | essencial  |
| `RF-09-154` | Mestre autor do desafio de coleta lista as séries abertas nele, com o nick do Guerreiro(a), o local, o estado e se há sensor com credencial ativa                                                                                                                                                                   | essencial  |
| `RF-09-117` | No desafio prático, o Mestre autor julga se o Guerreiro(a) cumpriu ao lançar o resultado da atividade marcada, abrindo a missão seguinte para ele; no quiz, o núcleo afere sozinho (documento 11 §2.2)                                                                                                              | essencial  |
| `RF-09-118` | Quiz do desbloqueio aceita quantas perguntas o Mestre declarar, cada uma com quatro alternativas e uma correta                                                                                                                                                                                                      | essencial  |
| `RF-09-119` | Mestre anexa a cada pergunta do quiz uma imagem opcional de até 1 MB                                                                                                                                                                                                                                                | essencial  |
| `RF-09-120` | Mestre grava, corrige e remove cada pergunta do quiz isoladamente — na sondagem como no desbloqueio —, sem regravar o quiz inteiro                                                                                                                                                                                  | essencial  |
| `RF-09-129` | No desafio de desbloqueio prático, o Mestre autor declara que forma de comprovação aceita — uma entre as seis formas de entrega do Guerreiro(a)                                                                                                                                                                     | essencial  |
| `RF-09-130` | No desafio prático, o Mestre autor declara o critério de aceite, em texto livre, que o Guerreiro(a) lê ao entregar e sob o qual é julgado                                                                                                                                                                           | essencial  |
| `RF-09-131` | No desafio prático, o Mestre autor declara um título curto, que é o que a vitrine exibe ao lado do nick do Guerreiro(a)                                                                                                                                                                                             | essencial  |
| `RF-09-132` | A bancada dos desafios práticos a julgar exibe a produção entregue e o critério de aceite, ao lado do Guerreiro(a), da missão e do momento da declaração                                                                                                                                                            | essencial  |
| `RF-09-133` | O julgamento do desafio prático tem dois vereditos: cumpriu, que grava o resultado da atividade com o desfecho e abre a missão seguinte, e publicável, que leva ou não a entrega à vitrine pública                                                                                                                  | essencial  |
| `RF-09-146` | Julgar que o Guerreiro(a) cumpriu o prático de missão com recompensa declarada já entrega a recompensa, com a baixa no mesmo ato, quando quem julga é vinculado à comunidade dele e há lastro; senão a aprovação vale e a entrega vai à fila de entregas pendentes do Mestre vinculado (PRD-07)                     | essencial  |
| `RF-09-134` | O Mestre autor registra, no julgamento, o motivo em linguagem simples, que o Guerreiro(a) lê                                                                                                                                                                                                                        | essencial  |
| `RF-09-141` | No desafio prático, o Mestre autor declara, opcionalmente, qual kit recebido como recompensa de missão da trilha o prático apresenta; a comprovação aprovada vira o primeiro registro do kit e abre a customização dele. Distinguir o kit da camisa e do livro é responsabilidade do Mestre autor, nessa declaração | essencial  |
| `RF-09-155` | Mestre autor marca uma atividade da missão como desafio prático, uma por missão, que então não tem quiz; a marca leva forma de comprovação, critério de aceite, título curto e kit                                                                                                                                  | essencial  |
| `RF-09-156` | Na atividade em equipe marcada como prático, o cumpriu vale para cada integrante presente: abre a missão seguinte, põe a comprovação no acervo e abre o kit de cada um                                                                                                                                              | essencial  |

### 6.5 Banco do Quiz ao Vivo

| ID         | Requisito                                                                                | Prioridade |
| ---------- | ---------------------------------------------------------------------------------------- | ---------- |
| `RF-09-36` | Mestre cadastra pergunta de múltipla escolha com quatro alternativas e uma correta       | essencial  |
| `RF-09-37` | Aplicação recusa pergunta sem quatro alternativas ou sem a alternativa correta declarada | essencial  |
| `RF-09-38` | Pergunta não tem tempo próprio: o ritmo é de quem conduz a partida                       | essencial  |
| `RF-09-39` | Pergunta é vinculada à trilha e à missão a que se refere                                 | essencial  |
| `RF-09-40` | Mestre filtra as suas perguntas por trilha e missão ao montar o banco de uma aula        | essencial  |
| `RF-09-41` | Banco cadastrado fica disponível para a partida conduzida na App 03                      | essencial  |

### 6.6 Minhas turmas e lançamentos

| ID          | Requisito                                                                                                                                                                                                               | Prioridade |
| ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| `RF-09-42`  | Mestre vê apenas as suas turmas, as suas atividades e os Guerreiros e Guerreiras delas                                                                                                                                  | essencial  |
| `RF-09-43`  | Mestre lança a atividade realizada que propôs, com data, participantes e equipes                                                                                                                                        | essencial  |
| `RF-09-44`  | Mestre atribui o resultado: realizada, com mérito ou mérito extra por auxílio aos colegas                                                                                                                               | essencial  |
| `RF-09-45`  | Mestre registra presença do seu encontro e ajusta o que o App 01 não capturou                                                                                                                                           | essencial  |
| `RF-09-46`  | Mestre lança pontuação negativa da sua aula com motivo, efetivada sem revisão de Admin                                                                                                                                  | essencial  |
| `RF-09-47`  | Lançamento não é editável; correção é ajuste que referencia o original                                                                                                                                                  | essencial  |
| `RF-09-48`  | Toda escrita do Mestre entra na trilha de auditoria com autor, papel, data e hora                                                                                                                                       | essencial  |
| `RF-09-49`  | Aplicação recusa lançamento de atividade que não é do Mestre autenticado                                                                                                                                                | essencial  |
| `RF-09-50`  | Aplicação leva o Mestre ao painel do dia da sua aula, operado na App 03                                                                                                                                                 | desejável  |
| `RF-09-73`  | Minhas turmas lista as atividades on-line entre encontros; as presenciais do encontro aparecem só dentro da aula, para lançamento                                                                                       | essencial  |
| `RF-09-74`  | Na App 09, o Mestre lança um Guerreiro(a) por envio; o lançamento da equipe inteira de uma vez segue na API, que a App 03 usa (revisto em 2026-11-27)                                                                   | essencial  |
| `RF-09-75`  | Marco alcançado com recompensa declarada vira pendência de entrega para o Mestre: na App 09 a fila é da **comunidade**; na App 01, a do **encontro** — só quem tem presença registrada naquela aula                     | essencial  |
| `RF-09-76`  | Mestre confirma a entrega da recompensa do marco, gerando a baixa no livro-razão: no encontro, o recurso sai do **ponto de apoio da aula**; fora dele, da **aula imediatamente anterior** da comunidade do Guerreiro(a) | essencial  |
| `RF-09-113` | Mestre valida a conservação de cada bem recebido a pedido do Guerreiro(a), creditando 1 ponto extra por item, uma vez por encontro, no aparelho do encontro (PRD-04 `RF-04-84`), e não nesta aplicação                  | essencial  |
| `RF-09-143` | Mestre abre a ficha de cada Guerreiro(a) ativo das comunidades do seu vínculo vigente, por nick e avatar                                                                                                                | essencial  |
| `RF-09-144` | A ficha exibe o histórico de pontuação — data, origem, valor, trilha ou poder e motivo da conduta — e os saldos regular e extra                                                                                         | essencial  |
| `RF-09-145` | Na aula, o Mestre vê os presentes — presença não anulada, por nick, nome e avatar, com hora e modo de comprovação                                                                                                       | essencial  |
| `RF-09-148` | Na tela da aula, o Mestre lança o resultado de uma atividade presencial sua num formulário: a atividade num _select_ e o Guerreiro(a) pelo nick, sem lista de atividades com botão nem identificador técnico            | essencial  |
| `RF-09-149` | O lançamento exige o comprovante do que o Guerreiro(a) produziu, numa das seis formas — texto, imagem, áudio, vídeo, arquivo ou link —, com a mídia enviada antes do lançamento                                         | essencial  |
| `RF-09-150` | Na atividade marcada como prático, o lançamento é o julgamento — cumpriu, publicável e motivo —; as demais atividades da missão se lançam sem ele                                                                       | essencial  |
| `RF-09-151` | A tela da aula lista os resultados lançados nela, com o comprovante, ao Mestre autor e ao Admin                                                                                                                         | essencial  |

### 6.7 Validações, filas e propostas

| ID         | Requisito                                                                                      | Prioridade |
| ---------- | ---------------------------------------------------------------------------------------------- | ---------- |
| `RF-09-51` | Mestre valida com parecer, ou recusa com motivo, o desafio extra proposto para a sua trilha    | essencial  |
| `RF-09-52` | Desafio extra recusado pelo Mestre não chega à fila de aprovação do Admin                      | essencial  |
| `RF-09-53` | Mestre aprova ou recusa solicitação de novo local dos Guerreiros e Guerreiras das suas trilhas | essencial  |
| `RF-09-54` | Solicitações de local em aberto aparecem com alerta enquanto não são tratadas                  | essencial  |
| `RF-09-55` | Mestre registra proposta de evolução da plataforma e acompanha o status na fila única          | essencial  |
| `RF-09-77` | Mestre cadastra disciplinas do apoio escolar, com nome, faixa de dificuldade e situação        | essencial  |
| `RF-09-78` | Mestre cadastra o conteúdo de cada disciplina, único insumo dos assistentes das Apps 05 e 01   | essencial  |
| `RF-09-79` | Mestre vê o motivo quando o Admin despublica conteúdo de apoio auditado, e corrige             | essencial  |

`RF-09-77` a `RF-09-79`, do apoio escolar, valem **a partir do Ciclo 02** (§3.2); a aplicação
do Ciclo 01 não os atende.

### 6.8 Recursos, absorção e ressarcimento

| ID         | Requisito                                                                                                                                                   | Prioridade |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| `RF-09-56` | Mestre vê as necessidades de recurso das comunidades a que está vinculado — as das aulas e as das recompensas de marco —, expressas em moedas da plataforma | essencial  |
| `RF-09-57` | Mestre assume a necessidade como aporte por absorção em um ato de confirmação                                                                               | essencial  |
| `RF-09-58` | Aporte por absorção nasce em nome do Mestre, marcado como ressarcível                                                                                       | essencial  |
| `RF-09-59` | Mestre acompanha a situação do ressarcimento do que absorveu                                                                                                | essencial  |
| `RF-09-60` | Aplicação não coleta nem exibe dado bancário; guarda apenas o comprovante da transferência                                                                  | essencial  |
| `RF-09-61` | A partir do Ciclo 02, Mestre registra empréstimo e devolução de exemplar do acervo permanente, com estado de conservação                                    | essencial  |

Correção, não decisão nova: a estratégia de conservação do acervo (documento 09) já restringiu
"uso em bancada com retirada registrada, guarda compartilhada pela equipe e o fluxo de
reposição" ao ciclo seguinte, e reduziu por isso o escopo de `RF-02-52` a `RF-02-56` no PRD-02
— sem tocar este requisito, que a mesma decisão alcança. No Ciclo 01, a conservação corre pelas
outras duas frentes já entregues — tombamento (PRD-07) e ficha de vida —, sem empréstimo.

### 6.9 Responsáveis, perfil público e avisos

| ID          | Requisito                                                                                                           | Prioridade |
| ----------- | ------------------------------------------------------------------------------------------------------------------- | ---------- |
| `RF-09-62`  | Mestre cadastra responsável apresentado no encontro e vincula Guerreiros e Guerreiras já ativos                     | essencial  |
| `RF-09-147` | Mestre informa no cadastro o e-mail opcional do responsável, e a lista mostra o acesso de cada um: e-mail e usuário | essencial  |
| `RF-09-122` | Mestre consulta os responsáveis das comunidades em que atua e os que ele próprio cadastrou                          | essencial  |
| `RF-09-63`  | Vínculo registra o grau de parentesco em texto livre                                                                | essencial  |
| `RF-09-64`  | Aplicação recusa o quarto vínculo de responsável para o mesmo Guerreiro(a)                                          | essencial  |
| `RF-09-65`  | Mestre cria credencial de usuário e senha provisória para responsável sem conta Google                              | essencial  |
| `RF-09-66`  | Mestre publica currículo, portfólio, redes sociais e artefatos comprobatórios da sua habilidade                     | essencial  |
| `RF-09-114` | Mestre define ou troca o próprio nick e avatar no card, sob a unicidade global e sem piso de moedas                 | essencial  |
| `RF-09-121` | Mestre cadastra e troca o próprio PIN de confirmação, de 4 dígitos, usado para confirmar identidade no App 01       | essencial  |
| `RF-09-67`  | Aplicação não cadastra Mestre nem cria acesso de Mestre                                                             | essencial  |
| `RF-09-68`  | Toda tela que coleta dado traz aviso discreto do que coleta, com acesso à área detalhada                            | essencial  |

### 6.10 Catálogo avulso e troca por pontos extras

| ID          | Requisito                                                                                  | Prioridade |
| ----------- | ------------------------------------------------------------------------------------------ | ---------- |
| `RF-09-99`  | Mestre cadastra item do catálogo avulso com nome, tipo de recurso, estoque e comunidade    | essencial  |
| `RF-09-100` | Cadastro do Mestre entra no catálogo sem homologação de Admin                              | essencial  |
| `RF-09-101` | Aplicação recusa publicar item do catálogo sem lastro registrado                           | essencial  |
| `RF-09-102` | Mestre altera o estoque do item e o retira do catálogo, com autoria registrada             | essencial  |
| `RF-09-103` | Preço vem da tabela de referência vigente e é exibido em pontos extras, sem campo editável | essencial  |
| `RF-09-104` | Mestre acompanha as trocas feitas na sua comunidade, com item, Guerreiro(a), preço e data  | essencial  |

### 6.11 Desafio extra proposto pelo Mestre

| ID          | Requisito                                                                                     | Prioridade |
| ----------- | --------------------------------------------------------------------------------------------- | ---------- |
| `RF-09-105` | Mestre propõe desafio extra vinculado a uma trilha em andamento, presencial ou on-line        | essencial  |
| `RF-09-106` | Proposta declara a recompensa, a quantidade e os pontos extras, recusando valor acima de 10   | essencial  |
| `RF-09-107` | Proposta declara o custeio: absorção do Mestre ou saldo de recurso já existente na plataforma | essencial  |
| `RF-09-108` | Validação pedagógica é dispensada quando o proponente é o Mestre autor da trilha              | essencial  |
| `RF-09-109` | Desafio extra de outro Mestre entra na fila de validação pedagógica do Mestre autor           | essencial  |
| `RF-09-110` | Toda proposta segue para aprovação de Admin, que confere o lastro antes da publicação         | essencial  |
| `RF-09-111` | Desafio direcionado exige justificativa pedagógica registrada                                 | essencial  |
| `RF-09-112` | Publicação reserva a recompensa; sem saldo, o desafio não publica                             | essencial  |

## 7. Regras de negócio

| ID         | Regra                                                                                                                                                                                                                                  | Invariante (doc 99 §6) | Fonte          |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------- | -------------- |
| `RN-09-01` | Trilha publicada vai ao ar sem aprovação prévia; a curadoria é auditoria posterior do Admin                                                                                                                                            | —                      | 03 §11         |
| `RN-09-02` | Trilha sem ao menos um desafio de coleta de dados reais não é publicável                                                                                                                                                               | 5                      | 02 §3, 03 §11  |
| `RN-09-03` | Trilha sem culminância com criação original não é publicável                                                                                                                                                                           | 5                      | 02 §4, 03 §11  |
| `RN-09-04` | A criação original é validada pelo Mestre autor e carrega a autoria por toda a vida do registro                                                                                                                                        | —                      | 02 §4, 11 §7   |
| `RN-09-05` | O conteúdo educacional publicado sai sob CC BY-SA, com crédito ao Mestre autor                                                                                                                                                         | —                      | 03 §1          |
| `RN-09-06` | Vídeo até 200 MB e arquivo até 20 MB por missão                                                                                                                                                                                        | —                      | 03 §11         |
| `RN-09-07` | O custo de _cloud_ entra no livro-razão pela fatura do período, nunca por medição no ato                                                                                                                                               | —                      | 04 §1          |
| `RN-09-08` | O Mestre lança apenas as atividades que propôs e as turmas em que atua                                                                                                                                                                 | —                      | 03 §11         |
| `RN-09-09` | A pontuação negativa lançada pelo Mestre é efetivada sem revisão de outro Admin                                                                                                                                                        | —                      | 02 §4, 03 §11  |
| `RN-09-10` | Pontos de habilidade só vêm de atividade realizada proposta por Mestre                                                                                                                                                                 | 8                      | 02 §4, 11 §5   |
| `RN-09-11` | O desafio extra exige validação do Mestre da trilha antes da aprovação do Admin                                                                                                                                                        | —                      | 04 §3          |
| `RN-09-12` | Nenhum recurso sai sem lastro; a falta da aula e da recompensa de marco vira necessidade publicada                                                                                                                                     | 9                      | 04 §1          |
| `RN-09-13` | Aporte por absorção é ressarcível e não gera armazenamento de dado bancário                                                                                                                                                            | —                      | 04 §1          |
| `RN-09-14` | A aplicação não cadastra Mestre: o cadastro é exclusivo de Admin, com habilidade comprovada                                                                                                                                            | 3                      | 02 §1, 03 §11  |
| `RN-09-15` | O responsável é cadastrado depois de se apresentar pessoalmente; no máximo três por Guerreiro(a)                                                                                                                                       | 3                      | 03 §9          |
| `RN-09-16` | O modelo de trilha é agnóstico de área do conhecimento e não pressupõe habilidade técnica de TI                                                                                                                                        | —                      | 03 §11, 11 §2  |
| `RN-09-17` | A dificuldade é gradual e acessível a toda a faixa de 6 a 16 anos, sem segmentação por idade                                                                                                                                           | 2                      | 02 §1          |
| `RN-09-18` | Nenhum conteúdo publicado exibe imagem real de Guerreiro(a)                                                                                                                                                                            | 12                     | 03 §12         |
| `RN-09-19` | Criação original só vai à vitrine com autorização do responsável                                                                                                                                                                       | 11                     | 03 §12         |
| `RN-09-20` | Catálogo de poderes do Ciclo 01: IA/Robótica e Poder do Território; os demais são ciclo futuro                                                                                                                                         | 13                     | 02 §2          |
| `RN-09-21` | Registro de coleta nasce válido; o Mestre audita por amostragem e pode invalidar com motivo                                                                                                                                            | 6                      | 02 §1, PRD-08  |
| `RN-09-22` | Toda trilha é paginada pelas etapas do ciclo, com a coleta aberta já na abertura                                                                                                                                                       | —                      | 11 §2.3        |
| `RN-09-23` | Nenhum retorno sai por e-mail no Ciclo 01, salvo a chave PIX do ressarcimento enviada ao Admin                                                                                                                                         | —                      | 03 §9, 04 §1   |
| `RN-09-24` | Toda atividade de trilha pertence a uma missão e declara modalidade e formato                                                                                                                                                          | —                      | 11 §§2.1, 4    |
| `RN-09-25` | Atividade avulsa, fora de trilha, é cadastro da gestão na App 03, não da autoria do Mestre                                                                                                                                             | —                      | 11 §4, 03 §11  |
| `RN-09-26` | Recompensa é conquistada em marco da trilha, nunca comprada com saldo de pontos                                                                                                                                                        | —                      | 02 §8          |
| `RN-09-27` | Lastro da recompensa de marco é conferido na entrega, nunca na publicação — a trilha é bem comum                                                                                                                                       | 9                      | 02 §8.1        |
| `RN-09-28` | Só a missão obrigatória conta no percurso do nível; a opcional pontua sem entrar no denominador                                                                                                                                        | 18                     | 11 §§2.2, 6    |
| `RN-09-29` | Toda trilha abre com missão de sondagem, e sem ela não publica                                                                                                                                                                         | 5                      | 11 §2.2        |
| `RN-09-30` | O resultado da sondagem não define nível: nível é percurso                                                                                                                                                                             | —                      | 11 §§2.2, 6    |
| `RN-09-31` | Toda atividade exige produção do Guerreiro(a): escrever, falar ou construir                                                                                                                                                            | 19                     | 02 §4, 11 §2.2 |
| `RN-09-32` | A retomada pontua uma vez por agendamento; refazer por conta própria não rende ponto novo                                                                                                                                              | —                      | 11 §§2.2, 5    |
| `RN-09-35` | A etiqueta ODS não pontua nem vira poder; é opcional no Ciclo 01 e obrigatória na trilha a partir do Ciclo 02                                                                                                                          | 20                     | 11 §2.1        |
| `RN-09-36` | A etiqueta da missão, ou a da trilha na falta dela, é herdada pelo desafio de coleta e pelo desafio extra                                                                                                                              | 20                     | 11 §2.1        |
| `RN-09-37` | Item do catálogo avulso só publica com lastro registrado                                                                                                                                                                               | 9                      | 02 §8.2        |
| `RN-09-38` | Preço do catálogo avulso é declarado em pontos extras e nunca deriva de moedas nem de reais                                                                                                                                            | 23                     | 02 §8.2        |
| `RN-09-39` | Recompensa de marco é conquistada, nunca trocada; a troca alcança só a recompensa avulsa                                                                                                                                               | 23                     | 02 §8          |
| `RN-09-40` | Pontos do desafio extra são no máximo 10, de qualquer proponente                                                                                                                                                                       | —                      | 04 §3          |
| `RN-09-41` | Validação pedagógica só é dispensada para o Mestre autor da própria trilha; Admin aprova sempre                                                                                                                                        | —                      | 04 §3          |
| `RN-09-42` | Desafio extra reserva a recompensa na publicação; sem saldo, não publica                                                                                                                                                               | 9                      | 04 §3, PRD-07  |
| `RN-09-43` | Quiz do desbloqueio exige ao menos uma pergunta declarada                                                                                                                                                                              | —                      | 11 §2.2        |
| `RN-09-44` | Pergunta gravada isoladamente exige enunciado, quatro alternativas e a correta                                                                                                                                                         | —                      | 03 §11         |
| `RN-09-45` | O tipo e o arquivo de um conteúdo não se alteram: trocar um deles é remover o conteúdo e cadastrar outro                                                                                                                               | —                      | 03 §11         |
| `RN-09-46` | A tela de cadastro não busca os bytes de nenhum conteúdo antes de o Mestre pedir para exibi-lo                                                                                                                                         | —                      | 03 §11         |
| `RN-09-47` | Atividade removida é carimbada, não apagada: sai da leitura e segue guardada para o fato que a aponta                                                                                                                                  | —                      | 03 §11         |
| `RN-09-48` | Corrigir o formato de uma atividade para fora do presencial limpa a aula declarada nela                                                                                                                                                | —                      | 03 §11         |
| `RN-09-49` | A natureza de uma atividade não se altera: trocá-la é remover a atividade e cadastrar outra                                                                                                                                            | —                      | 03 §11         |
| `RN-09-50` | Declarar desafio prático exige forma de comprovação, critério de aceite e título curto; o declarado antes dessa exigência segue valendo até ser redeclarado                                                                            | 5                      | 02 §4, 11 §2.2 |
| `RN-09-51` | O título curto é campo próprio do desafio prático, de no máximo 60 caracteres, e nunca o enunciado dele                                                                                                                                | —                      | 11 §8.2        |
| `RN-09-52` | Publicável só é aceito junto de cumpriu e só sobre declaração com comprovação gravada: na entrega presencial e na reprovação é recusado                                                                                                | —                      | 02 §4          |
| `RN-09-53` | O motivo é exigido em todo veredito negativo — não cumpriu, ou cumpriu e não publicável —, e dispensado em cumpriu e publicável                                                                                                        | —                      | 02 §4          |
| `RN-09-54` | O julgamento que diz não cumpriu não apaga a declaração: ela guarda o veredito e o motivo, e entregar de novo reabre a mesma linha                                                                                                     | —                      | 11 §2.2        |
| `RN-09-56` | Corrigir, mover e excluir missão são atos só do Mestre autor da trilha; o Admin não os executa                                                                                                                                         | —                      | 03 §11         |
| `RN-09-57` | A sondagem fica na primeira posição: não desce, e nenhuma missão sobe para o lugar dela                                                                                                                                                | 5                      | 03 §11         |
| `RN-09-58` | Missão excluída é carimbada, não apagada: sai da leitura de autoria e de execução, as seguintes sobem uma posição, e os fatos que a apontam seguem guardados                                                                           | —                      | 03 §11         |
| `RN-09-59` | Correção ou exclusão que deixa trilha publicada sem sondagem ou sem desafio de coleta é aceita e despublica a trilha no mesmo ato, com o Mestre autor como autor da situação e motivo gerado pelo núcleo que nomeia a missão e a trava | 5                      | 03 §11         |
| `RN-09-60` | O pendente da missão carimbada — entregas a julgar, recompensa de marco a entregar, desafio extra — segue visível ao Mestre para ser resolvido                                                                                         | —                      | 03 §11         |
| `RN-09-61` | Os materiais da missão são lista só de nomes, opcional; não travam a publicação e se corrigem em qualquer situação da trilha, só pelo Mestre autor (`RN-09-56`)                                                                        | —                      | 11 §2.2        |
| `RN-09-62` | A conservação do `RF-09-113` e a customização do kit recebido não pontuam o mesmo item no mesmo encontro: é uma ou outra                                                                                                               | —                      | 11 §5          |
| `RN-09-63` | A aprovação do prático não espera lastro: sem disponível, a missão seguinte abre e só a entrega fica pendente                                                                                                                          | —                      | 02 §8.1        |
| `RN-09-64` | O comprovante é obrigatório e é a produção do Resultado; a produção em texto, sem forma declarada, vale como comprovante em texto                                                                                                      | —                      | 11 §4          |
| `RN-09-65` | O julgamento é exigido no lançamento da atividade marcada como prático que o Guerreiro(a) não cumpriu, e recusado nas demais — sem marca, quiz, avulsa ou prático cumprido                                                             | —                      | 11 §4          |
| `RN-09-66` | Com declaração aguardando, o julgamento recai sobre ela; sem declaração, ou com a recusada, o Mestre declara em nome do Guerreiro(a) com o comprovante, recusado fora da forma aceita                                                  | —                      | 11 §4          |
| `RN-09-67` | O segredo da credencial de dispositivo aparece uma única vez, no arquivo entregue; a aplicação não o guarda nem o mostra de novo                                                                                                       | —                      | 03 §1.1        |
| `RN-09-68` | O prático vale a tabela da atividade, pela modalidade e pelo desfecho; o desbloqueio não credita nada à parte, e o julgado antes desta regra não muda                                                                                  | —                      | 11 §5          |
| `RN-09-69` | Missão com o prático declarado à parte das atividades migra à mão: o Mestre autor marca a atividade e declara nela o prático                                                                                                           | —                      | 11 §2.2        |
| `RN-09-70` | A marca de prático em atividade em equipe exige formato presencial; on-line, o prático é individual                                                                                                                                    | —                      | 11 §2.2        |
| `RN-09-71` | Julgado fora da tela da aula, o resultado do prático fica na aula em andamento da comunidade ou, fora do encontro, na imediatamente anterior                                                                                           | —                      | 11 §4          |

## 8. Modelo de dados

As entidades de trilha já existem no PRD-01; as de coleta, no PRD-08; as de recurso, no
PRD-07. Este PRD **acrescenta quatro entidades** ao núcleo — `Conteudo`, `BibliografiaDaMissao`,
`Culminancia` e `RecompensaDeMarco` — e detalha os atributos que a
autoria exige. A `Atividade`
já existe no PRD-01 e passa a **pertencer obrigatoriamente a uma missão** quando é
atividade de trilha.

```text
AUTORIA (esta aplicação escreve)        CONSOME (definidos em outro PRD)
Trilha                                  DesafioDeColeta      (PRD-08)
Missao                                  SerieDeColeta        (PRD-08)
Atividade                               RegistroDeColeta     (PRD-08)
Conteudo             [entidade nova]    Necessidade/Aporte   (PRD-07)
BibliografiaDaMissao [entidade nova]    ItemPatrimonial      (PRD-07)
Culminancia          [entidade nova]    DesafioExtra         (PRD-01)
RecompensaDeMarco    [entidade nova]    Responsavel          (PRD-01)
DesafioDeDesbloqueio                    SugestaoOuProposta   (PRD-01)
DesbloqueioDaMissao                     Auditoria            (PRD-01)
PerguntaDeQuiz
CriacaoOriginal
EtiquetaODS
Resultado / Presenca / Lancamento
```

| Entidade               | Atributos essenciais                                                                                                                                                                                                                                                                                                             |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `Trilha`               | nome, poder, área do conhecimento, Mestre autor, objetivo, situação (rascunho, publicada, despublicada), versão, licença, paginação pelas etapas                                                                                                                                                                                 |
| `EtiquetaODS`          | trilha ou missão, objetivo (1 a 18), meta opcional, declarada por, data — entidade do PRD-01                                                                                                                                                                                                                                     |
| `Missao`               | trilha, ordem, título, nível de dificuldade, **obrigatoriedade** (obrigatória ou opcional), **natureza** (sondagem ou comum), etapa do ciclo, cadência de retomada, **materiais** (lista de nomes), desafio de desbloqueio — no prático, com forma de comprovação aceita, critério de aceite e título curto, carimbo da exclusão |
| `Atividade`            | missão, título, descrição, **modalidade** (individual, equipe, equipe com familiar), **formato** (presencial ou on-line), natureza, recursos, **marca de desafio prático** (forma, critério, título curto e kit; uma por missão)                                                                                                 |
| `RecompensaDeMarco`    | trilha, marco (missão, etapa, batalha ou culminância), tipo de recurso, quantidade — sem ponto de apoio nem situação de entrega própria (PRD-07)                                                                                                                                                                                 |
| `Conteudo`             | missão, tipo (texto, imagem, link externo, vídeo, arquivo), corpo ou endereço, tamanho, autoria (própria ou de terceiro), fonte e autorização                                                                                                                                                                                    |
| `BibliografiaDaMissao` | missão, título do acervo, capítulo recomendado, Apoiador creditado                                                                                                                                                                                                                                                               |
| `Culminancia`          | trilha, descrição da criação original esperada, modalidade (individual ou equipe), critério de validação                                                                                                                                                                                                                         |
| `CriacaoOriginal`      | Guerreiro(a) ou equipe com o papel de cada integrante, trilha, culminância, situação (entregue, validada, devolvida), Mestre validador, data e hora                                                                                                                                                                              |
| `PerguntaDeQuiz`       | Mestre curador, trilha, missão, enunciado, quatro alternativas, alternativa correta                                                                                                                                                                                                                                              |
| `DesbloqueioDaMissao`  | Guerreiro(a), missão, momento — uma por par. No prático, a comprovação entregue (PRD-05) e o julgamento do Mestre autor: os vereditos **cumpriu** e **publicável**, o **motivo** em linguagem simples, quem julgou e quando. Veredito em aberto é declaração ainda não julgada                                                   |

Imutabilidade e versionamento:

- `CriacaoOriginal` **nunca perde a autoria**: devolver para ajuste muda a situação, não o
  autor.
- Editar trilha publicada gera **nova versão**; o percurso já realizado permanece atrelado à
  versão que o Guerreiro(a) cursou.
- `Conteudo` de terceiro sem fonte registrada não é publicável.
- `RecompensaDeMarco` **não debita saldo do Guerreiro(a)**: a entrega é baixa de recurso no
  livro-razão, exatamente como a entrega do exemplar Alpha na abertura da trilha.
- A entrega é entidade própria do PRD-07 (`EntregaDeRecompensa`), uma por Guerreiro(a) que
  recebe: a `RecompensaDeMarco` não guarda situação de entrega, e o ponto de apoio de onde o
  recurso sai vem da aula em andamento ou da imediatamente anterior da comunidade, não dela —
  a trilha é bem comum e não tem um.
- `Atividade` sem missão só existe como atividade avulsa da gestão (App 03).
- `DesbloqueioDaMissao` julgada como **não cumprida não se apaga**: guarda o veredito e o
  motivo, para que o Guerreiro(a) leia por que não passou, e entregar de novo
  **reabre a mesma linha** em vez de criar outra (`RN-09-54`). Não é reprovação persistida — é a
  devolutiva do Mestre, e não se apresenta nem se conta como fracasso.

## 9. Contratos de API

A aplicação segue as convenções do PRD-01 — prefixo `/v1`, token de sessão, erro em formato
único e filtro por comunidade e período. As rotas de coleta (`/desafios-de-coleta`,
`/auditoria/amostra`, `/registros/{id}/invalidacao`, `/solicitacoes-de-local/...`) são do
PRD-08 e as de recurso (`/necessidades/minhas`, `/aportes/absorcao`,
`/meus-aportes/ressarciveis`, `/itens-patrimoniais/...`) são do PRD-07, e a da credencial de
dispositivo (`/credenciais/dispositivo`) é do PRD-01 — não se repetem aqui.

| Método | Rota                                                      | Autenticação | Descrição                                                                                                                                                        |
| ------ | --------------------------------------------------------- | ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| POST   | `/v1/trilhas`                                             | Mestre       | Cria trilha em rascunho, vinculada a um poder                                                                                                                    |
| GET    | `/v1/trilhas/minhas`                                      | Mestre       | Trilhas do próprio Mestre, com a situação de cada uma                                                                                                            |
| POST   | `/v1/trilhas/{id}/missoes`                                | Mestre       | Acrescenta missão, com ordem, dificuldade e materiais                                                                                                            |
| POST   | `/v1/missoes/{id}/conteudos`                              | Mestre       | Cria conteúdo de texto, imagem ou link externo                                                                                                                   |
| PATCH  | `/v1/conteudos/{id}`                                      | Mestre       | Corrige corpo, endereço, autoria e fonte do conteúdo já cadastrado                                                                                               |
| DELETE | `/v1/conteudos/{id}`                                      | Mestre       | Remove o conteúdo, e o arquivo enviado sai do armazenamento com ele                                                                                              |
| POST   | `/v1/conteudos/{id}/arquivo`                              | Mestre       | Envia vídeo ou arquivo, em upload retomável, dentro do limite                                                                                                    |
| GET    | `/v1/conteudos/{id}/arquivo`                              | Persona      | Serve os bytes do arquivo ao Mestre autor e ao Guerreiro(a) inscrito                                                                                             |
| POST   | `/v1/missoes/{id}/bibliografia`                           | Mestre       | Vincula título e capítulo do acervo à missão                                                                                                                     |
| POST   | `/v1/missoes/{id}/atividades`                             | Mestre       | Cria atividade da missão, com modalidade e formato                                                                                                               |
| PATCH  | `/v1/atividades/{id}`                                     | Mestre       | Corrige título, descrição, modalidade, formato e produção esperada                                                                                               |
| DELETE | `/v1/atividades/{id}`                                     | Mestre       | Carimba a atividade; partida de quiz aberta impede a remoção                                                                                                     |
| GET    | `/v1/atividades/{id}/fatos`                               | Mestre       | Quantos fatos já apontam para a atividade, antes de confirmar remoção                                                                                            |
| GET    | `/v1/guerreiros/{id}/historico-de-pontuacao`              | Mestre       | Histórico de pontuação e saldos do Guerreiro(a) da comunidade do vínculo (PRD-01 §9)                                                                             |
| PATCH  | `/v1/missoes/{id}`                                        | Mestre       | Corrige título, dificuldade, obrigatoriedade, etapa, sondagem e materiais; despublica se quebrar trava                                                           |
| POST   | `/v1/missoes/{id}/ordem`                                  | Mestre       | Troca a posição da missão com a vizinha, para cima ou para baixo                                                                                                 |
| DELETE | `/v1/missoes/{id}`                                        | Mestre       | Carimba a missão e sobe as seguintes; despublica se quebrar trava                                                                                                |
| POST   | `/v1/missoes/{id}/desbloqueio`                            | Mestre       | Define o quiz que abre a missão seguinte, ou marca a atividade-prático, com forma, critério e título curto                                                       |
| POST   | `/v1/missoes/{id}/perguntas-do-desbloqueio`               | Mestre       | Acrescenta uma pergunta ao quiz, sem tocar nas demais                                                                                                            |
| PUT    | `/v1/perguntas-do-desbloqueio/{id}`                       | Mestre       | Corrige uma pergunta do quiz, sem tocar nas demais                                                                                                               |
| DELETE | `/v1/perguntas-do-desbloqueio/{id}`                       | Mestre       | Tira uma pergunta do quiz; a última é recusada                                                                                                                   |
| POST   | `/v1/perguntas-do-desbloqueio/{id}/imagem`                | Mestre       | Abre o envio retomável da imagem de uma pergunta do quiz                                                                                                         |
| PATCH  | `/v1/perguntas-do-desbloqueio/{id}/imagem`                | Mestre       | Confirma o envio, e só então a pergunta passa a ter imagem                                                                                                       |
| GET    | `/v1/perguntas-do-desbloqueio/{id}/imagem`                | Persona      | Serve os bytes da imagem ao Mestre autor e ao Guerreiro(a) inscrito                                                                                              |
| GET    | `/v1/missoes/desbloqueios-pendentes`                      | Mestre       | Declarações de desafio prático das próprias trilhas ainda não julgadas, com a produção entregue e o critério de aceite                                           |
| POST   | `/v1/missoes/{id}/desbloqueios/{guerreiro_id}/julgamento` | Mestre       | Julga o prático nos dois vereditos — cumpriu, com o desfecho, e publicável —, com o motivo; cumprido, grava o resultado e, com recompensa, entrega (`RF-09-146`) |
| POST   | `/v1/trilhas/{id}/ods`                                    | Mestre       | Declara ou altera a etiqueta ODS da trilha                                                                                                                       |
| POST   | `/v1/missoes/{id}/ods`                                    | Mestre       | Declara ou altera a etiqueta ODS de uma missão, se houver                                                                                                        |
| POST   | `/v1/missoes/{id}/retomada`                               | Mestre       | Declara a cadência de revisão espaçada da missão                                                                                                                 |
| POST   | `/v1/trilhas/{id}/recompensas-de-marco`                   | Mestre       | Declara a recompensa de um marco, com quantidade e lastro                                                                                                        |
| POST   | `/v1/recompensas-de-marco/{id}/entrega`                   | Mestre       | Confirma a entrega e gera a baixa no livro-razão                                                                                                                 |
| POST   | `/v1/trilhas/{id}/culminancia`                            | Mestre       | Declara a criação original esperada e o critério de validação                                                                                                    |
| POST   | `/v1/trilhas/{id}/publicacao`                             | Mestre       | Publica a trilha; recusa sem coleta ou sem culminância                                                                                                           |
| POST   | `/v1/trilhas/{id}/despublicacao`                          | Admin        | Despublica trilha auditada, com motivo registrado                                                                                                                |
| GET    | `/v1/trilhas/{id}`                                        | pública      | Trilha publicada, com licença e crédito do Mestre autor                                                                                                          |
| POST   | `/v1/perguntas`                                           | Mestre       | Cadastra pergunta com quatro alternativas e uma correta                                                                                                          |
| GET    | `/v1/perguntas/minhas`                                    | Mestre       | Banco do Mestre, filtrável por trilha e missão                                                                                                                   |
| GET    | `/v1/minhas-turmas`                                       | Mestre       | Turmas e atividades do próprio Mestre                                                                                                                            |
| POST   | `/v1/atividades/{id}/lancamentos`                         | Mestre       | Lança a atividade que propôs, com o comprovante e, na marcada como prático, o julgamento                                                                         |
| POST   | `/v1/atividades/{id}/lancamentos/comprovantes`            | Mestre       | Abre o envio do comprovante em mídia, antes do lançamento                                                                                                        |
| GET    | `/v1/missoes/{id}/desbloqueios/{guerreiro_id}`            | Mestre       | Situação do prático de um Guerreiro(a) e se o lançamento exige julgamento                                                                                        |
| GET    | `/v1/aulas/{id}/resultados`                               | Mestre       | Resultados lançados na aula nas atividades do Mestre, por nick, com o comprovante                                                                                |
| GET    | `/v1/resultados/{id}/comprovante`                         | Mestre       | Bytes do comprovante em mídia, ao Mestre autor e ao Admin                                                                                                        |
| POST   | `/v1/aulas/{id}/presencas`                                | Mestre       | Registra e ajusta presença do próprio encontro                                                                                                                   |
| GET    | `/v1/aulas/{id}/presencas`                                | Mestre       | Presentes da aula das suas comunidades, por nick e avatar, com hora e modo                                                                                       |
| POST   | `/v1/criacoes-originais/{id}/validacao`                   | Mestre       | Valida ou devolve a criação, creditando autoria e badge                                                                                                          |
| POST   | `/v1/desafios-extras/{id}/validacao`                      | Mestre       | Validação pedagógica, com parecer ou motivo da recusa                                                                                                            |
| GET    | `/v1/desafios-extras/a-validar`                           | Mestre       | Fila do que há para validar, das próprias trilhas                                                                                                                |
| POST   | `/v1/desafios-extras`                                     | Mestre       | Propõe desafio extra à própria trilha ou à de outro Mestre                                                                                                       |
| GET    | `/v1/guerreiros/vinculaveis`                              | Mestre       | Guerreiros e Guerreiras das suas comunidades, por nick e avatar                                                                                                  |
| POST   | `/v1/responsaveis`                                        | Mestre       | Cadastra responsável e vincula Guerreiros e Guerreiras                                                                                                           |
| GET    | `/v1/mestres/{id}/artefatos`                              | Mestre       | Lê os próprios artefatos, com os declarados no cadastro marcados                                                                                                 |
| POST   | `/v1/mestres/{id}/artefatos`                              | Mestre       | Publica currículo, portfólio, redes e artefatos comprobatórios                                                                                                   |
| PATCH  | `/v1/mestres/{id}/artefatos/{artefato_id}`                | Mestre       | Corrige rótulo e endereço, o do cadastro incluído; guarda o original                                                                                             |
| DELETE | `/v1/mestres/{id}/artefatos/{artefato_id}`                | Mestre       | Remove artefato próprio; recusa o declarado no cadastro                                                                                                          |
| PUT    | `/v1/eu/mestre/identidade`                                | Mestre       | Define ou troca o próprio nick e avatar                                                                                                                          |
| GET    | `/v1/eu/mestre/identidade`                                | Mestre       | Lê o próprio nick e avatar vigentes, sem dado de moeda                                                                                                           |
| POST   | `/v1/sugestoes`                                           | Mestre       | Registra proposta de evolução na fila única da gestão                                                                                                            |
| GET    | `/v1/desafios-de-coleta/{id}/series`                      | Mestre       | Séries abertas no desafio do Mestre autor, com nick, local, estado e se há sensor ativo                                                                          |

Erros previstos: publicação de trilha sem missão de sondagem (422); atividade de trilha sem
missão, sem modalidade ou sem formato (422); publicação
de trilha cujo marco prometa recompensa sem lastro (422); publicação de trilha sem desafio de
coleta (422) ou sem culminância (422);
upload acima do limite de 200 MB para vídeo ou 20 MB para arquivo (413); conteúdo de terceiro
sem fonte registrada (422); pergunta sem quatro alternativas ou sem correta declarada (422);
lançamento de atividade que não é do Mestre autenticado (403); tentativa de editar lançamento
(405); despublicação pedida por Mestre (403); quarto vínculo de responsável para o mesmo
Guerreiro(a) (422); cadastro de Mestre por esta aplicação (403); publicação de criação original
sem autorização do responsável (409); artefato comprobatório sem endereço ou sem rótulo (422);
remoção de artefato declarado por Admin no cadastro, ou acesso ao perfil de outro Mestre (403);
validação ou recusa de desafio extra sem parecer ou sem motivo (422), ou por quem não é o
Mestre autor da trilha (403); julgamento de desafio prático sem o
motivo num veredito negativo (422); publicável sobre o que não cumpriu ou sobre entrega
presencial (422); julgamento de declaração já julgada (422).

## 10. Requisitos não funcionais

- Web App responsivo **Mobile First**. O Mestre escreve trilha no computador, mas **lança
  resultado no celular, em pé, entre as bancadas** — as duas telas precisam servir.
- **Linguagem simples e zero jargão de TI**: nenhum campo pede código, HTML, _markup_ ou
  configuração técnica. É o requisito que sustenta o Mestre de humanas, artes ou esporte.
- **Upload tolerante a rede instável**: retomável, com progresso visível e sem recomeço do
  zero; a rede do ponto de apoio é a pior condição de projeto, não a exceção.
- **Rascunho salvo automaticamente**: perder texto de trilha por queda de rede é inaceitável.
- Desempenho em celular modesto, o mesmo do ponto de apoio.
- Escrita idempotente: reenviar o mesmo lançamento por falha de rede não duplica o registro.
- Acessibilidade digital no piso do documento 15 — **WCAG 2.2 AA** —, e linguagem simples
  também no conteúdo entregue ao Guerreiro(a).
- Idioma pt-BR; código aberto; conteúdo educacional sob CC BY-SA.

## 11. LGPD e proteção da criança

| Dado coletado                      | Finalidade                                                                       | Base legal        | Retenção                 | Quem acessa                         |
| ---------------------------------- | -------------------------------------------------------------------------------- | ----------------- | ------------------------ | ----------------------------------- |
| Artefatos comprobatórios do Mestre | Provar habilidade                                                                | consentimento     | enquanto durar o vínculo | gestão e visitante                  |
| Conteúdo autoral do Mestre         | Ensinar nas trilhas                                                              | consentimento     | permanente, sob CC BY-SA | público                             |
| Presença e resultado de atividade  | Registro da participação                                                         | consentimento     | enquanto durar o vínculo | gestão e responsável                |
| Pontuação negativa e motivo        | Aplicação do Código de Conduta                                                   | interesse público | enquanto durar o vínculo | gestão e responsável                |
| Criação original do Guerreiro(a)   | Autoria, portfólio e culminância                                                 | consentimento     | permanente, com autoria  | gestão e responsável                |
| Motivo do julgamento do prático    | Dizer ao Guerreiro(a) por que não passou, ou por que a entrega não vai à vitrine | consentimento     | enquanto durar o vínculo | Guerreiro(a), Mestre autor e gestão |
| Contato do responsável             | Canal oficial com a família                                                      | consentimento     | enquanto durar o vínculo | gestão                              |

- **O Mestre não vê imagem real de Guerreiro(a)** em nenhuma tela: a identificação é por nick e
  avatar, e a conferência biométrica acontece no núcleo.
- **Nenhum conteúdo publicado pode exibir imagem real de criança.** A tela de envio avisa isso
  antes do upload, e o material com rosto de Guerreiro(a) é recusado pela curadoria. No desafio
  prático, é no **critério de aceite** que o Mestre escreve essa exigência para a comprovação
  (`RF-09-130`).
- A **criação original** é do Guerreiro(a): fica guardada com autoria, mas **só vai à vitrine
  com autorização do responsável** — sem autorização, existe na plataforma e não em público.
- A **comprovação do prático** segue a mesma régua, com uma condição a mais: além da
  autorização do responsável, vai a público só se o Mestre autor a julgar **publicável**
  (`RF-09-133`). A comprovação de quem **não passou** fica guardada com o motivo, para o
  Guerreiro(a) rever o que entregou e entregar de novo — a retenção é a que o PRD-05 §11 já
  declara, e julgar não a encurta.
- O registro de **pontuação negativa** é dado sensível de criança: restrito à gestão e ao
  responsável, nunca em rota pública, ranking ou vitrine.
- Pedido de acesso, correção ou exclusão chega pela App 07 e é tratado pela gestão; **o registro
  de coleta do território não é apagado, e sim despersonalizado**, e a resposta ao responsável
  diz isso.
- Toda tela que coleta dado traz o aviso discreto do que se coleta, com acesso à área detalhada
  sobre destino e uso.

## 12. Critérios de aceite e métricas

- Atividade de trilha criada sem missão, sem modalidade ou sem formato é recusada; a mesma
  atividade, criada fora de trilha, é cadastro da gestão e não aparece na autoria do Mestre.
- Trilha cujo marco promete recompensa sem lastro registrado publica; o lastro é conferido na
  entrega (`RF-09-72`).
- Marco alcançado por um Guerreiro(a) gera pendência de entrega para o Mestre, e a confirmação
  baixa o recurso no livro-razão — **sem debitar saldo de pontos de ninguém**.
- Mestre vinculado à comunidade que aprova o prático de missão com recompensa, havendo lastro,
  entrega no mesmo ato; sem lastro, o Guerreiro(a) passa de missão e a entrega fica na fila.
- Declarar recompensa com tipo de recurso de finalidade consumo do encontro é recusado.
- Trilha sem desafio de coleta não publica, e a mensagem diz o que falta sem jargão.
- Trilha sem culminância com criação original não publica, pela mesma regra.
- Trilha completa publicada pelo Mestre fica visível **na hora**, sem passar por nenhuma
  aprovação, com a licença CC BY-SA e o crédito do autor na página pública.
- Admin despublica com motivo; o Mestre vê o motivo, e o percurso já feito pela turma continua
  atrelado à versão cursada.
- Mestre que tenta despublicar recebe 403; Mestre que tenta lançar atividade de outro recebe 403.
- Vídeo de 250 MB é recusado com a mensagem do limite; vídeo de 180 MB sobe e, derrubada a rede
  no meio, **retoma de onde parou**.
- Conteúdo de terceiro sem fonte registrada não publica.
- Pergunta com três alternativas é recusada; pergunta com quatro e uma correta entra no banco e
  aparece na partida aberta na App 03.
- Pontuação negativa lançada pelo Mestre é efetivada na hora e aparece na auditoria com o nome
  dele.
- Tentativa de editar lançamento devolve 405, e a correção aparece como ajuste com o original
  preservado.
- Desafio extra recusado pelo Mestre não aparece na fila de aprovação do Admin.
- Necessidade das atividades do Mestre aparece em moedas, e a absorção confirma a atividade sem
  intervenção de Admin.
- Quarto vínculo de responsável ao mesmo Guerreiro(a) é recusado.
- Criação original validada de Guerreiro(a) sem autorização do responsável **não** aparece na
  vitrine, e continua creditada dentro da plataforma.
- Uma trilha de área não técnica — sem nenhum campo de tecnologia — é publicável do começo ao
  fim, com sondagem, coleta e culminância.
- Trilha sem missão de sondagem é recusada na publicação, com o que falta dito em linguagem
  simples.
- Missão declarada opcional não entra no denominador do nível, e a obrigatória entra.
- Nenhuma tela desta aplicação exibe imagem real de Guerreiro(a).

Hipóteses do Ciclo 01 (documento 10): este PRD **sustenta H1** — sem trilha publicada não há
trilha a iniciar, e é o número de Guerreiros e Guerreiras que iniciam uma trilha que mede a
hipótese. Sustenta **H5**, porque é o Mestre autor que escreve tanto a sondagem quanto os
desafios de desbloqueio — as duas medidas comparadas. Contribui para **H3**, porque a
absorção do Mestre é uma das fontes de lastro, e para **H4**, porque a dificuldade gradual por
missão é o que permite a mesma trilha atender dos 6 aos 16 anos.

## 13. Decisões tomadas neste PRD

| Decisão                                                                                                                                                 | Gravada em          | Linha do doc 09                                             |
| ------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------- | ----------------------------------------------------------- |
| Trilha vai ao ar sem aprovação prévia; Admin audita por amostragem e despublica                                                                         | 03 §11              | Publicação e curadoria da trilha                            |
| Publicação travada sem sondagem, sem desafio de coleta e sem culminância                                                                                | 03 §11              | Trava de publicação da trilha                               |
| Conteúdo da missão: texto, imagem, link e upload de vídeo (200 MB) e arquivo (20 MB)                                                                    | 03 §11              | Conteúdo da missão                                          |
| Pergunta do Quiz ao Vivo em múltipla escolha, quatro alternativas, sem tempo                                                                            | 05 §5               | Formato da pergunta do Quiz ao Vivo                         |
| Conteúdo educacional publicado sob licença CC BY-SA                                                                                                     | 03 §1               | Licença do conteúdo educacional                             |
| Atividade de trilha pertence a uma missão, com modalidade e formato                                                                                     | 11 §§2.1, 4         | Atividade da missão                                         |
| Recompensa de marco conquistada na trilha, nunca comprada com pontos                                                                                    | 02 §8.1             | Recompensa conquistada em marco                             |
| Missão declarada obrigatória ou opcional; só a obrigatória conta no nível                                                                               | 11 §§2.2, 6         | Missão obrigatória ou opcional                              |
| Missão de sondagem abre toda trilha e é a terceira trava de publicação                                                                                  | 11 §2.2             | Missão de sondagem — terceira trava                         |
| Toda atividade exige produção do Guerreiro(a); a leitura automática é hipótese                                                                          | 02 §4, 11 §2.2      | Produção obrigatória na atividade                           |
| Cadência da retomada declarada pelo Mestre, com padrão sugerido no campo                                                                                | 11 §§2.2, 5         | Revisão espaçada — quem define a cadência                   |
| Camisa conquistada no marco de missão, não entregue a todo inscrito                                                                                     | 02 §8, 04 §1, 05 §3 | Camisa como recompensa de marco                             |
| Catálogo avulso cadastrado pelo Mestre sem homologação, com lastro e estoque                                                                            | 02 §8.2             | Troca de pontos extras por recompensa avulsa                |
| Preço do catálogo vindo de tabela de referência da gestão, com piso de 25 pontos                                                                        | 02 §8.2             | Quem fixa o preço do catálogo avulso                        |
| Mestre propõe desafio extra, presencial ou on-line, com teto de 10 pontos                                                                               | 04 §3               | Desafio extra — proponente, teto e custeio                  |
| Custeio do desafio extra por absorção do proponente ou saldo da plataforma                                                                              | 04 §3               | Desafio extra — proponente, teto e custeio                  |
| Validação pedagógica dispensada só para o Mestre autor; Admin aprova sempre                                                                             | 04 §3               | Desafio extra — proponente, teto e custeio                  |
| Upload em lista fechada de formatos, moderado pela auditoria por amostragem                                                                             | 03 §11              | Formatos e moderação do upload do Mestre                    |
| Padrão de retomada sugerido no campo da cadência: 2, 7 e 21 dias                                                                                        | 11 §2.2             | Cadência padrão da revisão espaçada                         |
| Amostra semanal de coleta: 10% dos registros por série ativa, mínimo de um                                                                              | 02 §1               | Composição da amostra de auditoria de coleta                |
| Conta de _cloud_ entra sempre por fatura; nenhuma aplicação mede consumo por ato                                                                        | 04 §1               | Custos de construção e conta de _cloud_                     |
| Bibliografia aponta para o exemplar tombado, com vínculo opcional                                                                                       | 05 §3               | Bibliografia da missão e bem tombado                        |
| Conteúdo de terceiros registrado com a fonte, em campo de texto                                                                                         | 03 §11              | Conteúdo de terceiros na missão                             |
| Fim de ciclo é ato de Admin, isolado, e não congela indicador                                                                                           | 02 §1               | Gatilho do fim de ciclo                                     |
| Mestre cadastra e troca o PIN de confirmação na App 09                                                                                                  | 03 §1.1             | Confirmação de identidade no encontro exige o PIN do adulto |
| Desbloqueio é fato do Guerreiro(a) na trilha; quiz o núcleo afere, prático o Mestre autor julga; o prático em equipe vale para cada integrante presente | 11 §2.2             | O desbloqueio da missão é fato do Guerreiro(a) na trilha    |
| Missão se corrige, se move e se exclui, em qualquer situação; excluir carimba e pode despublicar                                                        | 03 §11              | Correção, movimento e exclusão da missão                    |

As entidades novas — `Conteudo`, `BibliografiaDaMissao`, `Culminancia` e
`RecompensaDeMarco` — foram acrescentadas ao modelo do PRD-01, e a
`Atividade` passou a pertencer a uma missão. Na App 03 (PRD-02), a auditoria das trilhas
publicadas entrou como ação de Admin e o cadastro de atividade ficou restrito à **atividade
avulsa**.

Correção de rastreabilidade, não decisão: `RF-09-100` e `RF-09-101` nomeavam **dois requisitos
cada um** — o upload e o _template_, de um lado, e o catálogo avulso, de outro. O sentido do
catálogo já estava consolidado nas specs e mantém os números; o upload passa a `RF-09-115` e a
sugestão de retomada do _template_, a `RF-09-116`.

### Decisões de 2026-11-12

Decisão do fundador de 2026-11-12, elicitada em `/opsx:explore`: a **customização do kit
recebido** passa a ser fonte de ponto extra (documento 11 §5; linha "Customização do kit
recebido" do documento 09). Nesta aplicação ela entra pela declaração do kit no prático
(`RF-09-141`) e pela exclusão entre conservação e customização (`RN-09-62`). O julgamento da
customização é do Mestre da aula e acontece no aparelho do encontro (PRD-04), não aqui — e a
validação da conservação (`RF-09-113`) vai junto para lá, na mesma fila, para o Mestre escolher
por item uma ou outra.

### Decisões de 2026-11-13

Decisão do fundador de 2026-11-13, em `/opsx:propose`: na tela da trilha, a missão inteira
recolhe quando a etapa aberta tem mais de uma (documento 15 §6.1; linha "A missão inteira
recolhe na etapa com mais de uma" do documento 09) — `RF-09-142`.

No mesmo dia: o Mestre abre a ficha do Guerreiro(a) da comunidade do seu vínculo e lê ali o
histórico de pontuação, com os saldos (documento 11 §5; linha "Histórico de pontuação do
Guerreiro(a)" do documento 09) — `RF-09-143` e `RF-09-144`.

### Decisões de 2026-11-16

Decisão do fundador de 2026-11-16, em `/opsx:propose`: o **template da missão sai desta
aplicação** para simplificar a autoria (linha "Template da missão retirado da App 09" do
documento 09). Saem `RF-09-85` a `RF-09-89`, `RF-09-91`, `RF-09-95`, `RN-09-33`, `RN-09-34`,
a entidade `SugestaoDeEstrutura` e a rota `POST /v1/missoes/{id}/estrutura`; o `RF-09-116`
passa a abrir a cadência sugerida no próprio campo.

### Decisões de 2026-11-20

Decisão do fundador de 2026-11-20, em `/opsx:propose` (linha "Presentes da aula em Minhas
turmas" do documento 09): a aula cancelada deixa de vir do núcleo em `GET /v1/minhas-turmas`;
a seção de atividades presenciais sai de Minhas turmas (`RF-09-73` reescrito); e a aula
lista os presentes (`RF-09-145`).

Decisão do fundador de 2026-11-27, em `/opsx:propose` (mesma linha do documento 09): cada
presente da aula aparece também pelo nome, ao lado do nick e do avatar (`RF-09-145`).

Decisão do fundador de 2026-11-20 (linha "Consumo do encontro e recompensa de marco" do
documento 09; PRD-07 v12): a recompensa declarada exige tipo de finalidade recompensa
(`RF-09-71`, `RF-09-84`); aprovar o prático com recompensa já é a entrega quando quem julga é da
comunidade e há lastro, e sem lastro só a entrega espera (`RF-09-146`, `RN-09-63`); fora do
encontro, o recurso sai da aula imediatamente anterior da comunidade, sem escolha do Mestre
(`RF-09-76`); e o Mestre vê também a necessidade da recompensa (`RF-09-56`).

### Decisões de 2026-11-27

Decisão do fundador de 2026-11-27, em `/opsx:propose` (linha "Lançamento do resultado com
comprovante e julgamento do prático" do documento 09): o lançamento sai da tela própria e vai
para a tela da aula, um Guerreiro(a) por envio (`RF-09-148`, `RF-09-74` revisto); a produção
vira o comprovante obrigatório (`RF-09-149`, `RN-09-64`); o julgamento do prático vem no mesmo
envio, com a declaração em nome do Guerreiro(a) (`RF-09-150`, `RN-09-65`, `RN-09-66`); e a
aula lista os lançados (`RF-09-151`).

### Decisões de 2026-12-01

Decisão do fundador de 2026-12-01 (linha "Sensor de temperatura do território" do documento
09): a credencial do sensor de temperatura é emitida na Área do Mestre, que entrega o arquivo
de configuração do sensor preenchido, e o Guerreiro(a) só escreve o Wi-Fi (`RF-09-152`,
`RF-09-153`, `RN-09-67`). Na mesma data, em `/opsx:propose` da fatia 42: o Mestre chega à série
pela lista das séries abertas no seu desafio (`RF-09-154`).

### Decisões de 2026-12-14

Decisão do fundador de 2026-12-14, em `/opsx:explore` (linha "O desafio prático é uma atividade
da missão" do documento 09): o prático passa a ser uma atividade da missão, marcada pelo Mestre
autor, e lançar o resultado dela é o julgamento (`RF-09-26`, `RF-09-117`, `RF-09-133`,
`RF-09-150`, `RF-09-155`, `RN-09-65`); vale a tabela da atividade e saem os 5 pontos do prático
— saem `RF-09-135` e `RN-09-55` (`RN-09-68`); em equipe, o cumpriu vale para cada integrante
presente, com acervo e kit (`RF-09-156`); a missão antiga migra à mão (`RN-09-69`); e o
prático em equipe é sempre presencial (`RN-09-70`). Julgado fora da tela da aula, o resultado fica
na aula em andamento ou na imediatamente anterior (`RN-09-71`).

## 14. Pendências que permanecem

- **Valores da tabela de preços do catálogo avulso**: a tabela de referência e o piso de 25
  estão decididos; os preços por tipo são cadastro da gestão e dependem do calendário do
  Ciclo 01. **Trava** o `RF-09-99` na prática, não no desenho.
- **Mapeamento dos livros nas trilhas**: qual capítulo apoia qual missão das trilhas 1 e 2 é
  trabalho de leitura do acervo, não de ferramenta — mas sem ele a bibliografia nasce vazia.
- **Revisão pedagógica das trilhas 1 e 2** antes da primeira turma: sem aprovação prévia na
  ferramenta, a conferência é combinada fora dela.
- **Quais recompensas em quais marcos**: a regra está decidida — recompensa se conquista em
  marco —, mas o catálogo do Ciclo 01 ainda não diz que marco entrega o quê. **Trava** o
  `RF-09-71` na prática, não no desenho.
- **`RF-02-71` continua sem rota**: o Admin lê a autoria de trilha, missão e atividade sem
  editá-la, mas o `GET /trilhas/{id}` deste PRD é público e só serve trilha publicada. Sem
  ela, a App 03 não tem por onde listar a trilha de um Mestre — **trava** a tela de
  despublicação, que entrega testada por contrato, sem tela, até a pendência ser decidida.
- **Processos de auditoria ainda não implementados vão ao Ciclo 02**: a amostragem semanal de
  coleta (`RF-09-35`, `RN-09-21`) e a trilha de auditoria das escritas do Mestre (`RF-09-48`).
  Decisão do fundador, 2026-08-28, documento 09 §1.

Cinco saíram desta lista, decididas: os **formatos aceitos no upload** — lista fechada de MP4,
WebM, JPG, PNG, WebP, MP3 e PDF, com moderação pela auditoria mensal por amostragem —, a
**cadência padrão da retomada**, que o campo sugere em 2, 7 e 21 dias, a **composição da
amostra de coleta**, de 10% da semana por série ativa com mínimo de um, o **provedor da
leitura da produção** — o Ciclo 01 usa o Google Gemini, com o processamento na nuvem e o consumo
lançado como recurso de _cloud_ (documento 03 §§1, 7, 8) —, e a **situação da trilha**, que
fecha em três valores — rascunho, publicada, despublicada —, com o `RF-09-11` corrigido para
"volta a ser editável, como rascunho" e a republicação privativa do Mestre autor pelas mesmas
travas da publicação (documento 03 §11).

O `RF-09-119` também não guarda pendência: além do teto e dos formatos, ficou decidido que a
imagem **sobrevive à redeclaração** do desafio pela referência devolvida, que o **núcleo serve
os bytes** ao Mestre autor e ao Guerreiro(a) inscrito, e que substituir a pergunta **não apaga**
a que alguma submissão já respondeu (documento 03 §11).

## 15. Rastreabilidade

| Requisito                                          | Origem                                                                |
| -------------------------------------------------- | --------------------------------------------------------------------- |
| `RF-09-01` a `RF-09-13`                            | 11 §2 (anatomia da trilha) e 03 §11 (publicação e curadoria)          |
| `RF-09-14` a `RF-09-25`                            | 03 §11 (conteúdo e upload), 05 §3 e 11 §2.1 (bibliografia)            |
| `RF-09-26` a `RF-09-28`                            | 02 §§1, 3, PRD-08 (desafio de coleta e série temporal)                |
| `RF-09-29` a `RF-09-34`                            | 02 §4 e 11 §7 (criação original, autoria e badge)                     |
| `RF-09-35`                                         | PRD-08 (auditoria por amostragem da coleta)                           |
| `RF-09-36` a `RF-09-41`                            | 05 §5 (Quiz ao Vivo) e PRD-02 (condução da partida)                   |
| `RF-09-42` a `RF-09-50`                            | 03 §11 e 11 §§4, 5 (lançamentos e motor de pontuação)                 |
| `RF-09-51` a `RF-09-52`                            | 04 §3 (desafios extras e validação pedagógica)                        |
| `RF-09-53` a `RF-09-55`                            | PRD-08 (solicitação de local) e 03 §§7, 9, 10, 11 (fila única)        |
| `RF-09-56` a `RF-09-61`                            | 04 §1 e PRD-07 (necessidades, absorção, ressarcimento e acervo)       |
| `RF-09-62` a `RF-09-65`                            | 03 §9 e PRD-01 (cadastro do responsável e credencial provisória)      |
| `RF-09-66` a `RF-09-67`                            | 02 §1 e 03 §11 (prova de habilidade e governança de personas)         |
| `RF-09-114`                                        | 02 §1 e 11 §8.2 (nick e avatar do Mestre)                             |
| `RF-09-68`                                         | 03 §12 (aviso visível de coleta e área detalhada)                     |
| `RF-09-69` e `RF-09-70`                            | 11 §§2.1, 4 (atividade dentro da missão)                              |
| `RF-09-71` a `RF-09-76`                            | 02 §8.1 e 11 §2.1 (recompensa conquistada no marco)                   |
| `RF-09-77` a `RF-09-79`                            | 03 §§7, 11 (apoio escolar) — a partir do Ciclo 02                     |
| `RF-09-80` a `RF-09-84`                            | 11 §2.2 (modelo de missão) e 02 §§3, 8                                |
| `RF-09-90`                                         | 04 §1 (custo de _cloud_ por fatura)                                   |
| `RF-09-113`                                        | 11 §5 (conservação do bem recebido, ponto extra por item)             |
| `RF-09-92` a `RF-09-98`                            | 11 §2.1 e 04 §4 (etiqueta ODS da trilha e cobertura)                  |
| `RF-09-99` a `RF-09-104`                           | 02 §8.2 (recompensa avulsa) e 11 §5 (troca por pontos extras)         |
| `RF-09-105` a `RF-09-112`                          | 04 §3 (desafio extra: proponente, teto, custeio e validação)          |
| `RF-09-115`                                        | 03 §11 (lista fechada de formatos do upload)                          |
| `RF-09-116`                                        | 11 §2.2 (cadência padrão sugerida no campo)                           |
| `RF-09-117`                                        | 11 §2.2 (o desbloqueio é fato do Guerreiro(a); julgamento do prático) |
| `RF-09-118`                                        | 11 §2.2 (quantas perguntas o Mestre quiser, quatro alternativas cada) |
| `RF-09-119`                                        | 03 §11 (teto de 1 MB por pergunta, formatos da lista fechada)         |
| `RF-09-121`                                        | 03 §1.1 (PIN de confirmação do adulto)                                |
| `RF-09-122`                                        | 02 §1 (consulta dos responsáveis cadastrados)                         |
| `RF-09-147`                                        | 02 §1 (e-mail e acesso do responsável)                                |
| `RF-09-120` e `RN-09-44`                           | 03 §11 (a pergunta do quiz se grava uma a uma, completa)              |
| `RF-09-123` a `RF-09-126`, `RN-09-45` e `RN-09-46` | 03 §11 (o conteúdo se corrige, se remove, se exibe e se reordena)     |
| `RF-09-127`, `RF-09-128` e `RN-09-47` a `RN-09-49` | 03 §11 (a atividade da missão se corrige e se remove)                 |
| `RF-09-129` a `RF-09-131`, `RN-09-50` e `RN-09-51` | 02 §4 e 11 §§2.2, 8.2 (o acervo: forma, critério e título do prático) |
| `RF-09-132` a `RF-09-134`, `RN-09-52` a `RN-09-54` | 02 §4 e 11 §§2.2, 5 (os dois vereditos e o motivo do prático)         |
| `RF-09-155`, `RF-09-156`, `RN-09-68` a `RN-09-71`  | 11 §§2.2, 4, 5 (o prático é uma atividade da missão)                  |
| `RF-09-146`, `RN-09-63`                            | 02 §8.1 e 04 §1 (aprovação do prático como entrega)                   |
| `RF-09-136` a `RF-09-139`, `RN-09-56` a `RN-09-60` | 03 §11 (a missão se corrige, se move e se exclui)                     |
| `RF-09-140` e `RN-09-61`                           | 11 §2.2 (os materiais da missão)                                      |
| `RF-09-141` e `RN-09-62`                           | 11 §§2.2, 5 (customização do kit recebido)                            |
| `RF-09-142`                                        | 15 §6.1 (a missão inteira recolhe na etapa)                           |
| `RF-09-143` e `RF-09-144`                          | 11 §5 (histórico de pontuação do Guerreiro(a))                        |
| `RF-09-145`                                        | 03 §11 (os presentes da aula)                                         |
| `RF-09-148` a `RF-09-151`, `RN-09-64` a `RN-09-66` | 11 §4 (o comprovante do Resultado e o julgamento no lançamento)       |
| `RF-09-152` a `RF-09-154` e `RN-09-67`             | 03 §1.1 (credencial de dispositivo emitida na App 09)                 |
