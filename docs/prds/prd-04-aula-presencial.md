# PRD-04 — App 01: Aula presencial (onboarding, trilhas e equipes)

## 1. Identificação

| Campo            | Valor                                                             |
| ---------------- | ----------------------------------------------------------------- |
| PRD              | PRD-04                                                            |
| Aplicação        | App 01 — Aula presencial (onboarding, trilhas e equipes)          |
| Onda             | 2                                                                 |
| Situação         | aprovado                                                          |
| Versão e data    | v6 — 2026-12-14                                                   |
| Depende de       | PRD-01, PRD-02; o caminho das equipes depende também do PRD-09    |
| Documentos-fonte | 02 §§1, 5, 9, 03 §§1.1, 3, 4, 12, 05 §§4, 5, 06 §3, 11 §§4, 5, 15 |

## 2. Contexto e objetivo

O App 01 é **a aplicação da aula presencial**, usada pelos próprios Guerreiros e Guerreiras. Ao
abrir, ela pergunta o que a pessoa quer:

- **Onboarding**, de uso individual: **cadastrar quem chega pela primeira vez** — por voz ou
  por chat, sem formulário, com a IA conduzindo e confirmando cada dado.
- **Presença**, de uso individual: **registrar a presença de quem já é da casa**, por nick e
  imagem, e voltar à tela inicial.
- **Equipes**, de uso em equipe e só com a presença registrada: formar a equipe e, nela, a
  missão em que ela está, o conteúdo e a atividade do dia e o assistente de trilhas.

O onboarding roda **continuamente durante o encontro**, não só na abertura, porque a dinâmica
da aula é assíncrona: os Guerreiros e Guerreiras chegam em ritmos diferentes e a porta fica
aberta. Nada disso funciona sozinho — o App 01 só abre dentro da janela de uma **aula agendada
na App 03**, e é dela que sai a comunidade de quem se cadastra naquele momento.

A aula presencial tem **dois ou mais aparelhos, um por equipe**: é neles que a turma trabalha a
trilha e responde ao quiz. As **equipes são formadas pelos próprios Guerreiros e Guerreiras**,
aqui, e valem para aquela aula. Fora do encontro presencial — nas aulas remotas e no uso
cotidiano — quem atende é a App 05 (PRD-05).

Entregue o App 01, o Ciclo 01 ganha o dado que sustenta a hipótese **H1**: quantos Guerreiros e
Guerreiras entram, quantos voltam e com que frequência. Sem ele, a presença vira lista de papel
e o cadastro vira digitação de terceiro — que é justamente o que a entrada por nick e imagem
existe para impedir.

## 3. Escopo

### 3.1 Dentro do escopo

#### Caminho do onboarding (individual)

- Tela inicial Mobile First com a escolha entre **onboarding**, **presença**, **equipes** e
  **trilhas e missões**; no onboarding, dois caminhos: **começar por áudio** e **começar por
  texto**.
- Conversa conduzida por IA, tolerante a respostas fora de ordem, capaz de repetir e confirmar.
- Abertura da sessão de trabalho: identificação da aula vigente e, havendo mais de uma no mesmo
  horário, pergunta única sobre em qual comunidade a aplicação está operando.
- Bloqueio da aplicação fora da janela de qualquer aula agendada.
- Verificação da **condição de funcionamento**: câmera no aparelho e Mestre ou Admin presente.
- Cadastro do novo Guerreiro(a): nome, nick, forma de tratamento, data de nascimento ou idade e
  características do avatar.
- Conferência da **unicidade do nick** na conversa, com sugestão de variações.
- Captura da imagem e geração do _template_ biométrico **no próprio aparelho**, com descarte
  imediato da fotografia.
- Registro do consentimento do responsável, com data, hora e quem testemunhou.
- Caminho da criança sem o responsável: cadastro sem imagem, com intervenção do Mestre ou Admin.
- Identificação do Guerreiro(a) já cadastrado por **nick e imagem** e registro automático da
  presença na atividade, presencial ou on-line.
- Confirmação manual pelo Mestre ou Admin quando a identificação falha.
- Fila local de presença com a rede fora, sincronizada quando ela volta.
- Aviso visível do que se coleta, com acesso à área detalhada de direitos.

#### Caminho das equipes (em equipe)

- Entrada do Guerreiro(a) por **nick e imagem**, só com a presença do encontro já registrada.
- **Formação da equipe pelos próprios Guerreiros e Guerreiras**: criar com nome, renomear,
  entrar e sair, com o
  limite de cinco integrantes e o de um familiar de 17 anos ou mais. A equipe vale para a aula
  em andamento e **encerra com ela**.
- Participação em **mais de uma equipe** no encontro; na partida de quiz, várias equipes
  disputam e cada Guerreiro(a) joga por **uma única**.
- **Equipe da trilha**: formada no mesmo aparelho e **homologada pelo Mestre presente**, a
  partir de quando a composição fica fixa. É ela o sujeito da criação original da culminância.
- **Missão da equipe**: onde ela está, o conteúdo e a atividade do dia.
- **Entrega da produção da missão** no aparelho compartilhado, por escrita, fala ou foto do
  que a equipe fez à mão, com devolutiva construtiva e descarte de foto e áudio na leitura.
- **Assistente de trilhas por voz ou texto**: quiz e explicação de conceitos das trilhas, no
  corpus fechado que os Mestres cadastraram.
- **Quiz ao Vivo:** recebimento da pergunta e envio da resposta pelo aparelho da equipe.
- **Troca de pontos extras por recompensa avulsa**, aberta pelo Mestre no encerramento do
  encontro, com entrega no ato e baixa no livro-razão.

#### Caminho das trilhas e missões (individual)

- Entrada do Guerreiro(a) por **nick e imagem**, só com a presença do encontro já registrada; e
  acesso direto no desfecho do caminho da presença, sem reabrir a sessão.
- **Escolha do poder e inscrição na trilha** no encontro, a partir do catálogo do ciclo.
- **Percurso do próprio Guerreiro(a)**: as trilhas em que está inscrito e, na escolhida, a missão
  em que está e a seguinte trancada, com o motivo.
- **Missão de sondagem** respondida no encontro, que abre a trilha, e **desafio de desbloqueio**
  submetido ali — quiz aferido pelo núcleo, ou desafio prático que aguarda o Mestre autor.
- **Atividades da aula** das equipes de que ele é integrante no encontro.
- Encerramento da **sessão de trabalho do aparelho**, na tela inicial, com o PIN de quem a abriu.

### 3.2 Fora do escopo

- Guarda do _template_ e conferência dele no login das demais aplicações: é o PRD-01.
- Vínculo do responsável com Guerreiros e Guerreiras **já cadastrados**: App 03 e App 09. O
  cadastro do responsável **mínimo**, quando a criança chega sem ele, é desta aplicação, no ato
  do encontro (§6.1).
- Anexo da digitalização do termo assinado: App 03, porque quem opera a câmera na porta da aula
  não é quem arquiva documento.
- Agenda das aulas, conferência e ajuste das presenças recebidas: App 03.
- Abertura e condução da partida de Quiz ao Vivo: App 03 (PRD-02). Aqui a equipe só recebe a
  pergunta e responde; o vínculo entre o aparelho e a equipe é estado do próprio aparelho, não
  entidade do núcleo (documento 05 §5).
- Autoria da trilha, do conteúdo e do banco de perguntas: App 09 (PRD-09).
- **Apoio às atividades escolares**, coleta de dados do território, ranking e canal de
  sugestões: são a App 05 (PRD-05), que atende as aulas remotas e o uso cotidiano. A App 05
  também **exibe** o catálogo avulso e o saldo, mas **não executa a troca**: ela é presencial
  e acontece aqui.
- **Entrega individual da produção** da missão: é a App 05. No encontro a entrega é da **equipe**,
  no caminho das equipes, e duas entregas sobre a mesma missão exigiriam regra que nenhum
  documento declara (decisão do fundador, 2026-09-25).
- **Progresso, retomadas e culminância** do percurso: são a App 05. Aqui o percurso aparece na
  missão em que o Guerreiro(a) está e na seguinte, nada além.
- **Cadastro do catálogo avulso** e do seu estoque: App 09 (PRD-09) e App 08 (PRD-14). Aqui só
  se troca e se entrega o que já está cadastrado e provido.
- **Recompensa de marco**: conquistada no marco e confirmada pelo Mestre na App 09, nunca
  trocada.
- **Captação do áudio ambiente da aula**: o antigo Modo Ouvinte **saiu do produto**.
- Troca de comunidade do Guerreiro(a): fora do Ciclo 01.

## 4. Personas e permissões

| Persona               | O que faz nesta aplicação                                                                                                                                                                                                | O que não pode fazer                                                                                            |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------- |
| Guerreiro(a) novo     | Conversa com a IA, informa seus dados, escolhe o nick e o avatar, tem a imagem captada com o responsável                                                                                                                 | Informar a comunidade, escolher a aula, cadastrar-se fora da janela de uma aula                                 |
| Guerreiro(a) já ativo | Informa o nick, captura a imagem e tem a presença registrada; forma equipe, trabalha a trilha e joga o quiz                                                                                                              | Registrar presença de outra pessoa; alterar cadastro por aqui; editar equipe alheia                             |
| Responsável           | Assiste ao cadastro, assina o termo impresso e autoriza a captura da imagem                                                                                                                                              | Operar a aplicação; não tem tela própria aqui                                                                   |
| Mestre ou Admin       | Abre a sessão de trabalho, autentica o autocadastro do Guerreiro(a) sem ser autor dele, cadastra o responsável mínimo quando falta, testemunha o consentimento, confirma identidade e presença quando o app não consegue | Cadastrar-se em nome do Guerreiro(a); alterar presença já registrada ou composição de equipe — isso é na App 03 |

O **onboarding não tem login próprio**: quem opera é a dupla que está na sala. O Mestre ou Admin
autentica-se uma vez, ao abrir a sessão de trabalho do aparelho, e a partir daí a conversa é do
Guerreiro(a). O **caminho das equipes exige sessão do Guerreiro(a)**, aberta por nick e imagem
dentro da mesma sessão de trabalho do aparelho.

## 5. Jornadas principais

### 5.1 Abrir a sessão de trabalho do aparelho

1. O Mestre ou o Admin abre o App 01 no aparelho do ponto de apoio e autentica-se; o aparelho
   recebe o verificador do PIN dele, para confirmar identidade sem rede. Daqui em diante, e
   havendo rede, os **modelos de biometria carregam ao fundo**, para a primeira captura do
   encontro não pagar o carregamento inteiro — nada na tela espera por eles.
2. A aplicação consulta as **aulas vigentes** para a data e a hora correntes.
3. Não havendo nenhuma, ela avisa em uma frase que não há aula agendada e **não abre**.
4. Havendo **uma**, ela assume a comunidade daquela aula e segue.
5. Havendo **mais de uma** — aulas presenciais em comunidades diferentes no mesmo horário —, ela
   pergunta **uma única vez** em qual está operando e usa essa escolha até o fim da sessão.
   A sessão de trabalho **dura o que durar a janela da aula agendada**: encerrado o horário
   final declarado no agendamento, o aparelho exige nova autenticação do Mestre ou do Admin.
6. A aplicação verifica a **câmera** ao abrir cada caminho que precisa dela — não na abertura
   da sessão de trabalho. Sem câmera, não há onboarding: a mensagem orienta a usar outro
   aparelho.
7. A tela inicial fica aberta, com os dois caminhos — **onboarding** e **trilhas** —, pronta
   para o próximo que chegar.

### 5.2 Novo Guerreiro(a), com o responsável presente

1. A criança escolhe **áudio** ou **chat** e a IA se apresenta em linguagem simples, dizendo o
   que vai perguntar e por quê.
2. A conversa coleta, em qualquer ordem: **nome**, **nick**, **forma de tratamento**
   (Guerreiro ou Guerreira), **data de nascimento ou idade** e **características do avatar**.
3. A cada dado, a IA **repete e confirma**. Resposta fora de ordem é aceita e encaixada no
   campo certo; dado que falta é perguntado de novo ao final.
4. Nick já usado é recusado na hora, com **sugestão de variações** — o nick é único em toda a
   plataforma e é ele que localiza a pessoa na entrada.
5. Idade fora da faixa de **6 a 16 anos** interrompe o cadastro e chama o Mestre ou o Admin.
6. Confirmados os dados, a aplicação apresenta o **termo de consentimento** para a captura da
   imagem — exibido na tela e **lido em voz alta** na modalidade áudio.
7. O responsável **assina o termo impresso**, ali no encontro. O Mestre ou o Admin confirma na
   aplicação que o termo foi assinado e fica registrado como **testemunha**.
8. Só então a câmera captura a imagem. **No próprio aparelho** a aplicação verifica a
   vivacidade e gera o **descritor facial**; ao núcleo vai apenas o descritor, e a
   **fotografia é descartada sem sair do aparelho**.
9. O cadastro é criado **ativo**, vinculado à comunidade da aula vigente, e a **presença do dia
   é registrada** no mesmo ato.
10. A IA fecha a conversa dizendo o nick escolhido e como a criança vai entrar da próxima vez:
    **nick e foto, sem senha**.
11. A digitalização do termo assinado é anexada ao cadastro depois, pela gestão, na App 03. Até
    o anexo existir, a pendência aparece no painel do dia.

### 5.3 Novo Guerreiro(a), sem o responsável

1. Mesma conversa da jornada 5.2 até a confirmação dos dados.
2. Chegando à captura da imagem, a aplicação **não a executa**: sem responsável presente não há
   consentimento, e sem consentimento não há biometria.
3. O Mestre ou o Admin confirma na aplicação que a criança está na sala e o cadastro é criado
   **ativo, sem imagem**, com registro de quem confirmou.
4. O Guerreiro(a) participa de tudo. Enquanto não tiver imagem gravada, quem abre a sessão dele
   nas aplicações é o Mestre ou um Admin, no encontro.
5. Quando o responsável comparecer e aprovar a participação, a captura é feita pelo mesmo
   caminho da jornada 5.2, a partir do passo 6.

### 5.4 Presença de Guerreiro(a) já cadastrado

1. A criança informa o **nick**, por voz ou por texto.
2. A câmera captura a imagem, o aparelho gera o descritor e o núcleo o compara com o
   _template_ **daquele nick** — o nick restringe a busca, a imagem confirma.
3. Reconhecida, a **presença é registrada automaticamente** na atividade da aula vigente, e a
   tela devolve a confirmação em poucos segundos.
4. Presença já registrada no mesmo encontro não é duplicada: a aplicação avisa que ela já
   existe e volta à tela inicial.
5. Registrada a presença, a tela oferece **dois desfechos**: voltar ao início ou seguir às
   **trilhas e missões** dele (jornada 5.11), sem reabrir a sessão. O caminho Presença continua
   não levando às **equipes**, que são outro momento (jornada 5.7).
6. Guerreiro(a) **sem _template_ gravado** — cadastro feito sem o responsável, ou biometria
   recusada — segue direto para a confirmação humana da jornada 5.5, sem tentativa de captura.

### 5.5 Falha de identificação

1. Não reconhecida a imagem, a aplicação **não diz se o nick existe** e oferece nova tentativa.
2. Persistindo a falha, ela chama o Mestre ou o Admin que abriu a sessão de trabalho, que vem
   até a criança, **confirma a identidade** dela digitando o próprio **PIN** e registra a
   presença, com o nome de quem confirmou. A sessão de trabalho aberta no aparelho, sozinha,
   não confirma ninguém.
3. Captura ruim ou imagem que envelheceu: o Mestre ou o Admin recadastra a imagem de
   referência, e a substituição fica registrada.
4. Em nenhuma hipótese a falha deixa o Guerreiro(a) fora da aula.

### 5.6 Rede fora

1. Caindo a rede, a aplicação avisa na tela que está operando **sem conexão**.
2. A **presença** continua sendo registrada: o Mestre ou o Admin que abriu a sessão de trabalho
   confirma a criança pelo nick e pelo próprio PIN, conferido no aparelho, e o registro entra
   na **fila local**.
3. **Cadastro novo e reconhecimento facial ficam indisponíveis** enquanto não houver rede —
   nenhuma imagem de criança fica guardada no aparelho compartilhado.
4. Voltando a rede, a fila sincroniza sozinha, preservando **a hora do fato**, não a do envio.
5. Registro que falhar na sincronização aparece para a gestão como pendência do painel do dia.
6. No caminho das equipes, o **conteúdo já carregado continua legível**; formação de equipe,
   assistente e resposta de quiz **exigem rede** e voltam quando ela volta.

### 5.7 Formar a equipe da aula

1. O Guerreiro(a) entra pelo caminho **Equipes**, com nick e imagem — ou pela confirmação do
   adulto com PIN (jornada 5.5). Sem presença registrada no encontro, a aplicação o manda
   registrá-la antes, no caminho **Presença**, e não abre as equipes.
2. A tela mostra as **equipes já formadas naquela aula**, pelo nome e pelo avatar e nick dos
   integrantes, e o botão de criar uma nova.
3. Criando, ele **nomeia a equipe** — obrigatório, até 20 caracteres, sem repetir o nome de
   outra equipe da aula — e ela nasce com ele dentro; entrando em uma existente, o ingresso é
   imediato — não há aprovação, a formação é livre.
4. Qualquer integrante **renomeia** a equipe, com a mesma regra do nome, enquanto a composição
   puder mudar.
5. A aplicação recusa o **sexto integrante** e o **segundo familiar de 17 anos ou mais**.
6. O Guerreiro(a) pode integrar **mais de uma equipe** no mesmo encontro e sair de qualquer uma
   enquanto a aula durar.
7. **Encerrada a aula, as equipes se encerram com ela**: o histórico do que a equipe realizou
   permanece; a composição não é reaproveitada no encontro seguinte.

### 5.8 Trabalhar a trilha com a equipe

1. Escolhida a equipe do momento, o aparelho mostra **em que missão ela está**, o
   conteúdo daquela missão e a atividade do dia.
2. A equipe conversa com o **assistente de trilhas**, por voz ou por texto: pede explicação de
   um conceito ou responde ao quiz da missão.
3. O assistente responde **apenas a partir do corpus cadastrado pelos Mestres**. Fora dele,
   diz que o assunto ainda não está no material e orienta procurar um Mestre no encontro.
4. Pergunta sobre **tarefa escolar** recebe a mesma orientação: esse apoio é da App 05.
5. O **áudio da pergunta é descartado** assim que transcrito; guarda-se apenas a transcrição.
6. O microfone abre ao toque do botão de falar e **fecha ao fim da fala** — a aplicação não
   escuta a aula.

### 5.9 Jogar o Quiz ao Vivo

1. O Mestre abre a partida na App 03, declarando a atividade de Quiz ao Vivo e as equipes
   disputantes.
2. Várias equipes disputam a partida. No App 01, cada Guerreiro(a) entra pelo nick e imagem —
   já com a presença registrada no caminho Presença, que a entrada do quiz não repete — e o
   núcleo deriva **uma única equipe** para ele naquela partida — o aparelho não escolhe nem
   guarda vínculo algum, mesmo que o Guerreiro(a) integre outras equipes nas demais atividades
   do encontro.
3. A pergunta aparece **simultaneamente** em todos os aparelhos da partida.
4. A equipe se consulta e responde pelo seu aparelho; a resposta vale para **todos os
   integrantes** e a segunda tentativa é recusada.
5. O resultado da pergunta aparece quando quem conduz a partida o libera.
6. Equipe sem aparelho responde pelo aparelho do Mestre — falta de celular não tira ninguém da
   partida.

### 5.10 Trocar pontos extras por recompensa avulsa, ao fim do encontro

1. No fechamento do encontro, o Mestre **abre a troca** no aparelho. Fora desse momento a
   troca não existe: não há loja aberta entre encontros.
2. O Guerreiro(a) entra por nick e imagem, já com a presença do dia registrada, e vê o
   **catálogo avulso** da sua comunidade — o que há, o preço em **pontos extras** e o
   **estoque restante**.
3. Ele vê o próprio **saldo disponível**, e não o acumulado: o que dá para trocar hoje.
4. Escolhido o item, a aplicação **debita o saldo** e registra a troca. O **acumulado não
   muda** — nada do que ele conquistou é apagado.
5. O Mestre **entrega o item na hora** e confirma a entrega, que dá **baixa no livro-razão**.
   Não há reserva, fila nem promessa para o encontro seguinte.
6. Item sem estoque **não aparece** para troca. Saldo insuficiente recusa a troca com a
   diferença dita em pontos, nunca em reais.
7. **Pontos regulares nunca aparecem** nessa tela: eles não são moeda.

### 5.11 Ver as próprias trilhas e missões no encontro

1. A criança chega ao percurso por **dois caminhos**: o desfecho da presença que ela acabou de
   registrar, sem reabrir a sessão, ou o caminho **trilhas e missões** da tela inicial, entrando
   por nick e imagem como nos demais caminhos.
2. **Uma** trilha inscrita abre direto o percurso dela; **mais de uma** apresenta a lista para
   escolher. **Nenhuma** leva ao catálogo de poderes do ciclo, onde ela **escolhe o poder e se
   inscreve** na trilha ali mesmo — sem teto de quantas, e sem desinscrição, que não existe.
3. No percurso, ela vê **a missão em que está** e **a seguinte trancada, com o motivo** — não a
   lista inteira.
4. Quem acabou de se inscrever cai na **missão de sondagem**, que é a próxima do percurso, e pode
   **respondê-la ali**: respondida, a trilha abre, independentemente de quantas acertou.
5. Na missão liberada, ela pode **submeter o desafio de desbloqueio**: no quiz, o núcleo afere e
   diz quantas acertou; no prático individual, ela declara que cumpriu e a missão **aguarda o
   Mestre autor**, nunca reprovada. O prático em equipe se entrega no caminho das equipes.
6. Junto do percurso aparecem as **atividades da aula** das equipes de que ela é integrante no
   encontro. Quem não integra equipe lê isso, com enunciado distinto do de encontro sem
   programação declarada.
7. A **entrega da produção** não acontece aqui: ela é da equipe, no caminho das equipes.
8. Sem rede o caminho não abre, como os demais que pedem o Guerreiro(a), e nada fica enfileirado.

### 5.12 Confirmar a entrega da recompensa de marco, no encontro

1. O caminho é de **quem opera o aparelho** e aparece **só quando quem abriu a sessão de
   trabalho é Mestre** — o Admin nunca confirma entrega.
2. A fila é a **do encontro**: cada Guerreiro(a) com **presença registrada naquela aula** que
   alcançou marco com recompensa declarada e ainda não a recebeu. Quem não registrou presença
   não aparece — a pendência dele segue na App 09.
3. Cada pendência traz **nick e avatar**, a trilha, a missão que é o marco, o tipo de recurso e
   a quantidade. Nunca valor em moedas nem em reais.
4. O Mestre confirma e **entrega o item na hora**. O recurso sai do **ponto de apoio da aula**,
   sem escolha: a aula já o declara obrigatoriamente.
5. Confirmada, a pendência **sai da fila**, que é relida do núcleo — a mesma entrega pode ter
   sido confirmada na App 09 enquanto a tela estava aberta.
6. Recusa do núcleo — falta de lastro no ponto de apoio da aula, recompensa já entregue, presença
   ausente — é apresentada **como ela vem**, em linguagem simples.
7. Encontro **sem pendência alguma** diz que não há, e não apresenta erro.

### 5.13 Validar a conservação e julgar a customização, no encontro

1. A criança que customizou um kit recebido registra foto ou vídeo **só do kit, sem rosto**, e
   a descrição por voz ou texto — em casa, na App 05, ou no próprio percurso, no aparelho.
2. Com a sessão aberta por Mestre, o caminho **customizações a julgar** traz a fila do
   encontro, no molde da §5.12: só quem tem presença registrada naquela aula.
3. O Mestre da aula põe o kit ao lado do registro novo e do último aprovado do mesmo kit; sem
   registro, captura ali, com a descrição dita ou escrita pela criança.
4. Aprovada, rende 1 ponto extra e entra no acervo; reprovada, volta com o motivo e pode ser
   reenviada.
5. Na mesma fila, a pedido da criança, o Mestre valida a **conservação** de cada bem recebido
   — livro, camisa, kit —, 1 ponto extra por item. Para o kit, escolhe por item conservação ou
   customização: no mesmo encontro, o item pontua por uma só.

## 6. Requisitos funcionais

### 6.1 Onboarding e presença

| ID         | Requisito                                                                                                                                                                                                                                   | Prioridade |
| ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| `RF-04-01` | Tela inicial oferece a escolha entre onboarding, presença, equipes e trilhas e missões e, no onboarding, entre áudio e texto                                                                                                                | essencial  |
| `RF-04-02` | Aplicação abre somente dentro da janela de uma aula agendada para a data e a hora correntes                                                                                                                                                 | essencial  |
| `RF-04-03` | Havendo mais de uma aula vigente, a aplicação pergunta uma única vez em qual comunidade opera                                                                                                                                               | essencial  |
| `RF-04-04` | Aplicação verifica a presença de câmera e bloqueia a captura da imagem quando não há, sem bloquear o onboarding                                                                                                                             | essencial  |
| `RF-04-05` | Sessão de trabalho do aparelho é aberta por Mestre ou Admin autenticado                                                                                                                                                                     | essencial  |
| `RF-04-06` | IA conduz a conversa aceitando respostas fora de ordem, repetindo e confirmando cada dado                                                                                                                                                   | essencial  |
| `RF-04-07` | Cadastro coleta nome, nick, forma de tratamento, data de nascimento ou idade e características do avatar                                                                                                                                    | essencial  |
| `RF-04-08` | Aplicação recusa nick já existente e sugere variações antes de concluir o cadastro                                                                                                                                                          | essencial  |
| `RF-04-09` | Idade fora da faixa de 6 a 16 anos interrompe o cadastro e aciona o Mestre ou o Admin                                                                                                                                                       | essencial  |
| `RF-04-10` | Aplicação vincula o novo cadastro à comunidade da aula vigente, sem perguntá-la                                                                                                                                                             | essencial  |
| `RF-04-11` | Termo de consentimento é exibido na tela e lido em voz alta na modalidade áudio                                                                                                                                                             | essencial  |
| `RF-04-12` | Mestre ou Admin confirma na aplicação a assinatura do termo impresso e fica registrado como testemunha                                                                                                                                      | essencial  |
| `RF-04-13` | Captura da imagem só ocorre depois do registro do consentimento, com o responsável presente                                                                                                                                                 | essencial  |
| `RF-04-14` | Fotografia original é descartada assim que o _template_ biométrico é gerado, sem sair do aparelho                                                                                                                                           | essencial  |
| `RF-04-48` | Aparelho gera o _template_ no navegador, na ordem prova de vivacidade e descritor facial, e envia ao núcleo só o descritor                                                                                                                  | essencial  |
| `RF-04-64` | Tela da captura mostra o visor ao vivo da câmera, confirma por retorno abstrato o rosto enquadrado e a vivacidade, e detecta em laço até aprovar ou esgotar o tempo                                                                         | essencial  |
| `RF-04-65` | Falha de preparo da câmera ou dos modelos aparece na tela distinta da reprovação de vivacidade, e a captura conclui em aparelho sem aceleração gráfica                                                                                      | essencial  |
| `RF-04-15` | Cadastro sem o responsável é criado ativo e sem imagem, com registro de quem confirmou                                                                                                                                                      | essencial  |
| `RF-04-16` | Aplicação captura a imagem do Guerreiro(a) já cadastrado assim que o responsável aprova a participação                                                                                                                                      | essencial  |
| `RF-04-17` | Novo cadastro nasce ativo e registra a presença do dia no mesmo ato                                                                                                                                                                         | essencial  |
| `RF-04-18` | Guerreiro(a) já cadastrado informa o nick, captura a imagem e tem a presença registrada automaticamente                                                                                                                                     | essencial  |
| `RF-04-19` | Presença já registrada no mesmo encontro não é duplicada                                                                                                                                                                                    | essencial  |
| `RF-04-20` | Falha de identificação oferece nova tentativa sem revelar se o nick existe                                                                                                                                                                  | essencial  |
| `RF-04-21` | Mestre ou Admin confirma a identidade e registra a presença quando a identificação falha, o adulto que abriu a sessão de trabalho digitando o próprio PIN no ato, com registro de quem confirmou                                            | essencial  |
| `RF-04-22` | Mestre ou Admin recadastra a imagem de referência a partir da própria aplicação                                                                                                                                                             | desejável  |
| `RF-04-63` | Mestre ou Admin mede no aparelho a distância entre descritores capturados, para calibrar o limiar de comparação; descritor e imagem nunca saem do aparelho                                                                                  | desejável  |
| `RF-04-66` | A medição corre em duas séries — mesma pessoa dá o piso, pessoas diferentes dão o teto —, propõe o limiar e o grava no ponto de apoio da aula após confirmação                                                                              | essencial  |
| `RF-04-23` | Sem rede, a presença confirmada pelo nick e pelo PIN do Mestre ou Admin que abriu a sessão de trabalho, conferido no aparelho, entra em fila local e sincroniza depois                                                                      | essencial  |
| `RF-04-24` | Sem rede, cadastro novo e reconhecimento facial ficam indisponíveis, com aviso na tela — o descritor nasce no aparelho, mas a comparação é no núcleo                                                                                        | essencial  |
| `RF-04-25` | Sincronização preserva a hora do fato, não a do envio, e não duplica registro reenviado                                                                                                                                                     | essencial  |
| `RF-04-26` | Aplicação exibe aviso discreto do que coleta, com acesso à área detalhada de direitos, incluindo a medição do limiar                                                                                                                        | essencial  |
| `RF-04-27` | Aplicação encerra a conversa dizendo ao Guerreiro(a) como ele entrará da próxima vez                                                                                                                                                        | desejável  |
| `RF-04-28` | Aplicação volta à tela inicial ao fim de cada atendimento, pronta para o próximo que chegar                                                                                                                                                 | essencial  |
| `RF-04-67` | Caminho da presença termina no registro dela e oferece voltar à tela inicial ou seguir às trilhas e missões, sem levar às equipes                                                                                                           | essencial  |
| `RF-04-71` | Tela inicial encerra a sessão de trabalho do aparelho, e só ela, com o PIN de quem a abriu digitado no ato                                                                                                                                  | essencial  |
| `RF-04-60` | Cadastro do responsável mínimo no encontro coleta o **grau de parentesco** do vínculo com o Guerreiro(a)                                                                                                                                    | essencial  |
| `RF-04-75` | Aberta a sessão de trabalho e havendo rede, o aparelho **carrega os modelos de biometria ao fundo**, sem bloquear tela ou caminho algum, apresenta o andamento por modelo carregado e diz, sem interromper, quando não consegue carregá-los | essencial  |

### 6.2 Trilhas e equipes

| ID         | Requisito                                                                                                                                                                                                                           | Prioridade |
| ---------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| `RF-04-29` | Caminho das equipes abre sessão do Guerreiro(a) por nick e imagem                                                                                                                                                                   | essencial  |
| `RF-04-68` | Caminhos das equipes, do quiz e da troca só abrem para quem tem presença registrada no encontro, e o núcleo recusa equipe da aula sem ela                                                                                           | essencial  |
| `RF-04-30` | Guerreiro(a) cria equipe da aula, entra em equipe existente e sai dela, sem aprovação de terceiro                                                                                                                                   | essencial  |
| `RF-04-31` | Aplicação recusa o sexto integrante e o segundo familiar de 17 anos ou mais                                                                                                                                                         | essencial  |
| `RF-04-32` | Equipe é vinculada à aula em andamento e se encerra com ela, preservando o histórico realizado                                                                                                                                      | essencial  |
| `RF-04-33` | Guerreiro(a) integra mais de uma equipe no mesmo encontro                                                                                                                                                                           | essencial  |
| `RF-04-59` | Cada integrante declara o seu papel na formação da equipe, e ele vale para o encontro inteiro                                                                                                                                       | essencial  |
| `RF-04-34` | Tela mostra as equipes da aula pelo nome e pelo avatar e nick dos integrantes, sem qualquer dado pessoal                                                                                                                            | essencial  |
| `RF-04-69` | Equipe nasce com nome obrigatório, de até 20 caracteres e único na aula — ou na trilha                                                                                                                                              | essencial  |
| `RF-04-70` | Qualquer integrante renomeia a equipe, com a mesma regra do nome, enquanto a composição puder mudar                                                                                                                                 | essencial  |
| `RF-04-61` | Guerreiro(a) forma a equipe da trilha no aparelho, com os mesmos limites de composição da aula                                                                                                                                      | essencial  |
| `RF-04-62` | Mestre presente homologa a equipe da trilha, e a composição fica fixa a partir da homologação                                                                                                                                       | essencial  |
| `RF-04-45` | Equipe entrega a produção da missão por texto, áudio ou foto do manuscrito                                                                                                                                                          | essencial  |
| `RF-04-46` | Aplicação devolve retorno construtivo e descarta foto e áudio na leitura                                                                                                                                                            | essencial  |
| `RF-04-47` | Devolutiva automática não credita pontos; o resultado é lançado pelo Mestre                                                                                                                                                         | essencial  |
| `RF-04-35` | Aplicação mostra à equipe a missão em que está, o conteúdo e a atividade do dia                                                                                                                                                     | essencial  |
| `RF-04-36` | Assistente de trilhas responde por voz ou texto, apenas a partir do corpus cadastrado pelos Mestres                                                                                                                                 | essencial  |
| `RF-04-37` | Pergunta fora do corpus recebe recusa explicada, com orientação de procurar um Mestre no encontro                                                                                                                                   | essencial  |
| `RF-04-38` | Pergunta de tarefa escolar é encaminhada à App 05, sem ser respondida aqui                                                                                                                                                          | essencial  |
| `RF-04-39` | Microfone abre por ação do Guerreiro(a) e fecha ao fim da fala — salvo a janela da sondagem do `RF-04-77`; não há captação do áudio ambiente                                                                                        | essencial  |
| `RF-04-40` | Áudio da pergunta não chega ao núcleo: a fala é transcrita no aparelho e só a transcrição trafega                                                                                                                                   | essencial  |
| `RF-04-41` | Aparelho da equipe disputante recebe a pergunta da partida simultaneamente aos demais                                                                                                                                               | essencial  |
| `RF-04-42` | Na partida, o Guerreiro(a) joga por uma única equipe, ainda que integre outras no encontro                                                                                                                                          | essencial  |
| `RF-04-43` | Aparelho envia uma única resposta por pergunta, válida para todos os integrantes, e recusa a segunda                                                                                                                                | essencial  |
| `RF-04-44` | Resultado da pergunta aparece para a equipe quando quem conduz a partida o libera                                                                                                                                                   | essencial  |
| `RF-04-58` | Sem rede, o conteúdo já carregado continua legível; equipe, assistente e resposta de quiz ficam indisponíveis                                                                                                                       | essencial  |
| `RF-04-72` | Guerreiro(a) alcança o próprio percurso — trilhas inscritas, missão em que está, a seguinte trancada com o motivo — e as atividades das equipes dele na aula                                                                        | essencial  |
| `RF-04-73` | Guerreiro(a) responde à missão de sondagem, que abre a trilha, e submete o desafio de desbloqueio da missão no aparelho do encontro                                                                                                 | essencial  |
| `RF-04-74` | Guerreiro(a) escolhe o poder no catálogo do ciclo e inscreve-se na trilha pelo aparelho do encontro, sem teto de quantas e sem desinscrição                                                                                         | essencial  |
| `RF-04-76` | Guerreiro(a) entrega a comprovação do desafio prático pelo aparelho do encontro, com o critério de aceite e o aviso da mídia guardada, sem divergir da App 05                                                                       | essencial  |
| `RF-04-85` | No caminho das equipes, a comprovação do prático em equipe é entregue uma vez pelo aparelho da equipe e vale pela equipe da aula; o cumpriu vale para cada integrante presente (`RF-09-156`)                                        | essencial  |
| `RF-04-77` | Com o áudio ligado, a sondagem no aparelho do encontro é respondida por voz como na App 05 (`RF-05-97`, `RF-05-98`), sem divergir dela                                                                                              | essencial  |
| `RF-04-78` | A sondagem no aparelho do encontro tem o retorno por pergunta, a tela final e o refazer da App 05 (`RF-05-99` a `RF-05-101`), sem divergir dela                                                                                     | essencial  |
| `RF-04-79` | A programação do encontro mostra, junto da missão, os materiais que o Mestre autor declarou para a aula (`RF-09-140`)                                                                                                               | essencial  |
| `RF-04-80` | Guerreiro(a) registra, no próprio percurso do aparelho do encontro, a customização de kit recebido — foto ou vídeo só do kit e descrição por voz ou texto — e cancela o registro pendente, sem divergir da App 05                   | essencial  |
| `RF-04-81` | Com a sessão de trabalho aberta por Mestre, o aparelho oferece as customizações a julgar do encontro — só de quem tem presença registrada —, com o registro novo, a descrição e o último registro aprovado do kit lado a lado       | essencial  |
| `RF-04-82` | O Mestre da aula aprova ou reprova a customização com motivo em linguagem simples; sem registro prévio, captura ali a foto ou o vídeo do kit, com a descrição da criança                                                            | essencial  |
| `RF-04-83` | Aprovada a customização, o aparelho confirma o ponto extra e a entrada no acervo; recusa do núcleo — item já pontuado no encontro, kit sem prático aprovado — aparece como vem                                                      | essencial  |
| `RF-04-84` | Na mesma fila, o Mestre da aula valida, a pedido do Guerreiro(a), a conservação de cada bem recebido — 1 ponto extra por item, uma vez por encontro (`RF-09-113`) —, escolhendo por item conservação ou customização, nunca as duas | essencial  |

### 6.3 Troca por recompensa avulsa

| ID         | Requisito                                                                                             | Prioridade |
| ---------- | ----------------------------------------------------------------------------------------------------- | ---------- |
| `RF-04-49` | Mestre abre e fecha o momento de troca no encerramento do encontro; fora dele a troca não é oferecida | essencial  |
| `RF-04-50` | Aplicação exibe o catálogo avulso da comunidade, com preço em pontos extras e estoque restante        | essencial  |
| `RF-04-51` | Aplicação exibe ao Guerreiro(a) o saldo disponível de pontos extras, e não o acumulado                | essencial  |
| `RF-04-52` | Troca debita o saldo disponível, registra item, preço e data, e não altera o acumulado                | essencial  |
| `RF-04-53` | Aplicação recusa a troca com saldo insuficiente, dizendo a diferença em pontos                        | essencial  |
| `RF-04-54` | Item sem estoque não é oferecido para troca                                                           | essencial  |
| `RF-04-55` | Mestre confirma a entrega no ato, gerando a baixa no livro-razão                                      | essencial  |
| `RF-04-56` | Aplicação não oferece pontos regulares como moeda de troca em nenhuma tela                            | essencial  |
| `RF-04-57` | Troca exige rede; sem rede o momento de troca não abre                                                | essencial  |

## 7. Regras de negócio

| ID         | Regra                                                                                                                                                                                                                                         | Invariante | Fonte         |
| ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------- |
| `RN-04-01` | Sem aula agendada para a data e o horário, o App 01 não opera                                                                                                                                                                                 | 4          | 02 §1         |
| `RN-04-02` | O Guerreiro(a) nunca informa a comunidade: ela vem da aula vigente                                                                                                                                                                            | 4          | 02 §1         |
| `RN-04-03` | Sem câmera no aparelho, o onboarding segue pelo caminho sem imagem — só a captura fecha                                                                                                                                                       | —          | 03 §3.2       |
| `RN-04-04` | O Guerreiro(a) é a única persona com autocadastro                                                                                                                                                                                             | 3          | 02 §1         |
| `RN-04-05` | O nick é único em toda a plataforma                                                                                                                                                                                                           | —          | 02 §1         |
| `RN-04-06` | A imagem tem finalidade única: identificar o Guerreiro(a) — presença e autenticação                                                                                                                                                           | 12         | 03 §3.3       |
| `RN-04-07` | Sem termo assinado pelo responsável presente não há captura de imagem                                                                                                                                                                         | 11         | 03 §3.3       |
| `RN-04-08` | A fotografia original é apagada assim que o _template_ é gerado                                                                                                                                                                               | 12         | 03 §3.3       |
| `RN-04-09` | Recusar a biometria não exclui ninguém: a confirmação humana no encontro é a alternativa equivalente                                                                                                                                          | 11         | 03 §3.3       |
| `RN-04-10` | O cadastro nasce ativo sem autorização do responsável; ela só é exigida para a divulgação pública do perfil                                                                                                                                   | —          | 03 §12        |
| `RN-04-11` | A faixa etária dos Guerreiros e Guerreiras é de 6 a 16 anos                                                                                                                                                                                   | 2          | 02 §1         |
| `RN-04-12` | Nenhuma imagem de criança fica armazenada no aparelho compartilhado                                                                                                                                                                           | 12         | 03 §§3.3, 3.4 |
| `RN-04-13` | A presença é do fato, não do envio: a fila local preserva a hora em que a criança chegou                                                                                                                                                      | —          | 03 §3.4       |
| `RN-04-14` | Nenhuma tela da aplicação exibe a imagem de um Guerreiro(a) para outro                                                                                                                                                                        | 12         | 03 §12        |
| `RN-04-15` | A equipe é formada pelos próprios Guerreiros e Guerreiras e vale para aquela aula presencial                                                                                                                                                  | 15         | 02 §5         |
| `RN-04-16` | A equipe tem até 5 integrantes e no máximo 1 familiar de 17 anos ou mais                                                                                                                                                                      | 15         | 02 §5         |
| `RN-04-17` | O Guerreiro(a) integra várias equipes, mas joga a partida de quiz por uma só                                                                                                                                                                  | 15         | 02 §5, 05 §5  |
| `RN-04-18` | A gestão não forma nem edita equipe: acompanha as do dia no painel da App 03                                                                                                                                                                  | —          | 03 §5         |
| `RN-04-19` | O assistente responde apenas a partir do corpus fechado cadastrado pelos Mestres                                                                                                                                                              | —          | 03 §§4, 7     |
| `RN-04-20` | A aplicação não capta o áudio ambiente da aula; só o áudio dirigido ao assistente ou, na janela do `RF-04-77`, à sondagem                                                                                                                     | —          | 03 §4         |
| `RN-04-21` | Do áudio do assistente guarda-se apenas a transcrição, feita no aparelho                                                                                                                                                                      | —          | 03 §7         |
| `RN-04-22` | Uma resposta por equipe e pergunta, válida para todos os integrantes                                                                                                                                                                          | —          | 05 §5         |
| `RN-04-23` | Só o saldo de pontos extras é trocável; a troca nunca alcança o ponto regular                                                                                                                                                                 | 23         | 11 §5         |
| `RN-04-24` | A troca debita o saldo disponível e nunca o acumulado                                                                                                                                                                                         | 23         | 11 §5         |
| `RN-04-25` | O saldo disponível nunca fica negativo                                                                                                                                                                                                        | 23         | 11 §5         |
| `RN-04-26` | Recompensa de marco não é trocada; a troca alcança só a recompensa avulsa                                                                                                                                                                     | 23         | 02 §8         |
| `RN-04-27` | Entrega no ato da troca, sem reserva nem promessa para o encontro seguinte                                                                                                                                                                    | 9          | 02 §8.2       |
| `RN-04-28` | Preço e diferença aparecem sempre em pontos, nunca em reais nem em moedas                                                                                                                                                                     | 16         | 02 §8.2       |
| `RN-04-29` | A sessão de trabalho do aparelho vale pela janela da aula agendada, e cai com ela                                                                                                                                                             | —          | 03 §3.2       |
| `RN-04-30` | O papel do integrante é declarado na formação da equipe e vale para o encontro inteiro                                                                                                                                                        | —          | 02 §5         |
| `RN-04-31` | A reescrita por IA opera no App 01 ainda que um integrante esteja com a chave desligada                                                                                                                                                       | 11         | 03 §7.1       |
| `RN-04-32` | A medição do limiar guarda um descritor de referência por vez, descarta cada captura comparada no ato e do aparelho só saem o limiar confirmado e as distâncias medidas                                                                       | 12         | 03 §3.3       |
| `RN-04-33` | Sobre Guerreiro(a), a medição do limiar só é oferecida dentro do onboarding, depois do consentimento                                                                                                                                          | 11         | 03 §3.3       |
| `RN-04-34` | O visor ao vivo da câmera é permitido; o quadro capturado nunca volta à tela, antes ou depois do descritor                                                                                                                                    | 12         | 03 §3.3       |
| `RN-04-35` | A medição só conclui com no mínimo 8 capturas de piso e 8 de teto, estas de ao menos 2 pessoas, e maior piso menor que menor teto; séries que se sobrepõem não gravam limiar, e o valor proposto é o ponto médio entre os dois                | 12         | 03 §3.3       |
| `RN-04-36` | Erro que o núcleo declara no corpo único nunca é apresentado como recusa do reconhecimento: falha de rede, de validação, de chave ou de preparo do aparelho aparece como o que é, e só a recusa declarada pelo núcleo vira a frase do domínio | 25         | 03 §1         |
| `RN-04-37` | A sessão de trabalho aberta no aparelho não confirma identidade: só quem a abriu confirma, e só com o próprio PIN digitado no ato                                                                                                             | —          | 03 §1.1       |
| `RN-04-38` | O aparelho guarda só o verificador do PIN de quem abriu a sessão de trabalho, nunca o PIN; cinco erros seguidos o bloqueiam ali até novo login Google                                                                                         | —          | 03 §§1.1, 3.4 |
| `RN-04-39` | Toda equipe tem nome em texto livre, de até 20 caracteres, único — sem distinguir maiúsculas — entre as equipes da mesma aula ou da mesma trilha                                                                                              | 15         | 02 §5         |
| `RN-04-40` | Formar ou entrar em equipe, jogar o Quiz ao Vivo, trocar pontos extras e ver as próprias trilhas e missões exigem presença registrada no encontro                                                                                             | 15         | 02 §5, 03 §3  |
| `RN-04-41` | O PIN de quem abriu o aparelho é exigido também para encerrar a sessão de trabalho e para abrir a bancada de medição, conferido no aparelho, com um único contador de cinco erros para os três atos                                           | —          | 03 §§1.1, 3   |
| `RN-04-42` | A pré-carga dos modelos carrega **apenas os modelos** e nunca abre a câmera do aparelho; falha dela nunca bloqueia caminho algum nem substitui o aviso de preparo da captura                                                                  | —          | 03 §§3.3, 3.4 |
| `RN-04-43` | Prático em equipe só se entrega pela equipe da aula, no caminho das equipes; o individual, pelo percurso de cada um                                                                                                                           | —          | 11 §2.2       |

## 8. Modelo de dados

No caminho do onboarding a aplicação **escreve nas entidades que o PRD-01 já mantém**. O
caminho das equipes **acrescenta três entidades** ao núcleo — `RespostaDeQuiz`,
`ConsultaAoAssistente` e `ProducaoDaMissao` — e escreve em `Equipe`, que o núcleo já mantém. O
que existe só no aparelho é a **fila local**, que não é entidade do domínio e não sobrevive à
sincronização.

```text
CONSOME                        ESCREVE
Aula/Agenda (vigente)          Guerreiro(a)          — cadastro novo
ComunidadeVirtual              Credencial            — template biométrico
Trilha / Missao                Consentimento         — termo, testemunha, data e hora
PartidaDeQuiz                  Presenca              — registro do encontro
PerguntaDeQuiz                 Auditoria             — quem confirmou o quê
Corpus de apoio (App 09)       Equipe                — formada na aula, encerra com ela
                               RespostaDeQuiz        [entidade nova]
                               ConsultaAoAssistente  [entidade nova]
                               ProducaoDaMissao      [entidade nova]
```

| Entidade               | O que esta aplicação grava                                                                                    |
| ---------------------- | ------------------------------------------------------------------------------------------------------------- |
| `Guerreiro(a)`         | nome, nick, forma de tratamento, nascimento ou idade, avatar, comunidade da aula, situação ativa              |
| `Credencial`           | _template_ biométrico cifrado, criado a partir da captura; a fotografia não é persistida                      |
| `Consentimento`        | responsável, Guerreiro(a), tipo (captura biométrica), versão do termo, decisão, testemunha, data e hora       |
| `Presenca`             | Guerreiro(a), aula, hora do fato, forma do registro (reconhecimento ou confirmação humana), quem confirmou    |
| `Equipe`               | nome, aula a que pertence, integrantes com o papel de cada um, momento de formação e de encerramento          |
| `RespostaDeQuiz`       | partida, pergunta, equipe, alternativa escolhida, momento de chegada no servidor, acerto                      |
| `ConsultaAoAssistente` | Guerreiro(a) ou equipe, assistente (trilhas ou apoio escolar), transcrição da pergunta e da resposta, momento |
| `ProducaoDaMissao`     | equipe **ou** Guerreiro(a), missão, atividade, forma de entrega, transcrição, devolutiva, momento             |

Regras do modelo:

- `Equipe` **pertence a uma aula**: encerrada a aula, ela é fechada e não é reaproveitada; o
  que a equipe realizou permanece ligado a ela e a cada integrante.
- `RespostaDeQuiz` é única por equipe e por pergunta; a segunda tentativa é recusada.
- `ConsultaAoAssistente` guarda **apenas a transcrição** — o áudio não é persistido. É a mesma
  entidade que a App 05 usa para o apoio escolar (PRD-05).
- `ProducaoDaMissao` guarda **exatamente um** entre equipe e Guerreiro(a) — o App 01 sempre
  preenche a equipe, a porta individual do PRD-05 preenche o Guerreiro(a) — e **nunca** a foto
  nem o áudio: só a transcrição e a devolutiva sobrevivem à leitura (`RF-04-46`).
- `Consentimento` e `Auditoria` são somente inserção — revogação é registro novo.
- A fila local guarda **apenas presença**, nunca imagem, e é descartada assim que sincroniza.

## 9. Contratos de API

As convenções são as do PRD-01 — prefixo `/v1`, erro em formato único, data e hora com fuso.
A **sessão de trabalho do aparelho**, aberta pelo Mestre ou Admin presente, é o que autentica a
escrita: o cadastro continua sendo **autocadastro do Guerreiro(a)**, feito na presença deles.
Não existe rota de **conferência** de nick do onboarding: `RN-01-22` veda o oráculo de nick de
Guerreiro(a) por quem quer que pergunte, adulto autenticado incluído, pela resposta que
alcançaria, não por quem pergunta — nem a sessão do App 01 abre exceção. A tela envia o
cadastro direto; a recusa por nick em uso é onde o nick é conferido, e devolve, no próprio
corpo, até três variações já testadas contra todo papel (documento 09, 2026-08-21 e
2026-08-24).

| Método | Rota                                    | Autenticação     | Uso nesta aplicação                                                                                      |
| ------ | --------------------------------------- | ---------------- | -------------------------------------------------------------------------------------------------------- |
| GET    | `/v1/aulas/vigentes`                    | pública          | Descobrir a aula e a comunidade do momento                                                               |
| POST   | `/v1/guerreiros`                        | sessão do App 01 | Criar o cadastro, já vinculado à comunidade da aula                                                      |
| POST   | `/v1/responsaveis`                      | sessão do App 01 | Cadastrar o responsável mínimo — só o nome (`RF-04-60`)                                                  |
| POST   | `/v1/responsaveis/{id}/vinculos`        | sessão do App 01 | Vincular o responsável ao Guerreiro(a), com o grau de parentesco                                         |
| POST   | `/v1/consentimentos`                    | sessão do App 01 | Registrar o termo assinado, com testemunha, data e hora                                                  |
| POST   | `/v1/guerreiros/{id}/descritor`         | sessão do App 01 | Enviar o descritor gerado no aparelho, que vira _template_                                               |
| POST   | `/v1/aulas/{id}/presencas`              | sessão do App 01 | Registrar presença, por reconhecimento ou confirmação                                                    |
| POST   | `/v1/sessoes/guerreiro`                 | pública          | Conferir nick e imagem na chegada de quem já é cadastrado                                                |
| POST   | `/v1/sessoes/guerreiro/confirmacao`     | sessão do App 01 | Confirmar a identidade pelo nick e pelo PIN de quem confirma (`RF-04-21`)                                |
| GET    | `/v1/eu/pin-de-confirmacao/verificador` | sessão do App 01 | Receber, ao abrir a sessão de trabalho, o verificador do PIN de quem a abriu (`RF-04-23`)                |
| POST   | `/v1/aulas/{id}/presencas/sem-rede`     | sessão do App 01 | Sincronizar a presença confirmada sem rede, pelo nick e pela hora do fato, sem abrir sessão (`RF-04-23`) |

Rotas do caminho das equipes, todas autenticadas na **sessão do Guerreiro(a)**:

| Método | Rota                                  | Uso nesta aplicação                                                                                                                                                             |
| ------ | ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| GET    | `/v1/aulas/{id}/equipes`              | Listar as equipes já formadas na aula, por avatar e nick                                                                                                                        |
| POST   | `/v1/aulas/{id}/equipes`              | Criar equipe da aula, com quem a criou como primeiro integrante                                                                                                                 |
| POST   | `/v1/trilhas/{id}/equipes`            | Criar a equipe da trilha, com quem a criou como primeiro integrante (`RF-04-61`)                                                                                                |
| POST   | `/v1/equipes/{id}/homologacao`        | Homologar a equipe da trilha — única escrita desta lista sob a **sessão de trabalho**, do Mestre, e não sob a do Guerreiro(a) (`RF-04-62`)                                      |
| POST   | `/v1/equipes/{id}/integrantes`        | Entrar em uma equipe existente                                                                                                                                                  |
| PATCH  | `/v1/equipes/{id}`                    | Renomear a equipe — só quem a integra (`RF-04-70`)                                                                                                                              |
| DELETE | `/v1/equipes/{id}/integrantes/eu`     | Sair da equipe                                                                                                                                                                  |
| GET    | `/v1/equipes/{id}/missao`             | Programação do encontro, em lista — missão com os materiais, conteúdo e atividade do dia de cada atividade presencial da aula da equipe; restrita a quem a integra (`RF-04-35`) |
| POST   | `/v1/equipes/{id}/producao`           | Entregar a produção da missão — texto, áudio ou foto — na atividade corrente da equipe (`RF-04-45` a `RF-04-47`)                                                                |
| POST   | `/v1/assistente/trilhas/consultas`    | Perguntar ao assistente de trilhas e gravar a transcrição                                                                                                                       |
| GET    | `/v1/partidas-de-quiz/{id}/pergunta`  | Receber a pergunta em andamento no aparelho da equipe                                                                                                                           |
| POST   | `/v1/partidas-de-quiz/{id}/respostas` | Enviar a resposta da equipe, nunca do aparelho de onde veio                                                                                                                     |

Rotas do momento de troca por recompensa avulsa (`RF-04-49` a `RF-04-57`), oferecido só com o
Mestre na sessão de trabalho:

| Método | Rota                    | Autenticação                                 | Uso nesta aplicação                                            |
| ------ | ----------------------- | -------------------------------------------- | -------------------------------------------------------------- |
| GET    | `/v1/catalogo-avulso`   | trabalho (sondagem), Guerreiro(a) (exibição) | Sondar a abertura do momento e exibir o catálogo da comunidade |
| GET    | `/v1/eu/pontos-extras`  | sessão do Guerreiro(a)                       | Exibir o saldo disponível de pontos extras (PRD-07 §9)         |
| POST   | `/v1/aulas/{id}/trocas` | sessão de trabalho                           | Confirmar a entrega, com o `guerreiro_id` da sessão aninhada   |

Rotas do registro da customização pela criança, no percurso (`RF-04-80`), todas na **sessão do
Guerreiro(a)** — as mesmas da App 05 (PRD-05 §9):

| Método | Rota                                        | Uso nesta aplicação                                                |
| ------ | ------------------------------------------- | ------------------------------------------------------------------ |
| GET    | `/v1/eu/customizacoes`                      | Kits com customização aberta e os próprios registros, com situação |
| POST   | `/v1/eu/customizacoes`                      | Registrar a customização do kit, com a descrição                   |
| POST   | `/v1/customizacoes/{id}/envios`             | Abrir a sessão de envio da foto ou do vídeo do kit                 |
| POST   | `/v1/customizacoes/{id}/envios/confirmacao` | Confirmar o envio; só então o registro aguarda o Mestre da aula    |
| POST   | `/v1/customizacoes/{id}/cancelamento`       | Cancelar o próprio registro pendente                               |

Erros previstos: nenhuma aula vigente (200 com lista vazia — é o que mantém a aplicação
fechada); nick já usado (422, com as variações sugeridas no corpo); idade fora da faixa (422);
imagem não reconhecida (401, sem revelar se o nick existe); captura sem consentimento registrado
(422); presença já registrada — na volta à porta do mesmo encontro ou no reenvio da fila local —
devolvida sem erro (201, com o registro e o momento do fato originais, sem duplicar; é a
aplicação, não o núcleo, quem avisa a criança); sexto integrante ou segundo familiar de 17 anos
ou mais na equipe (422); equipe de aula já encerrada (409); segunda resposta da mesma equipe para
a mesma pergunta (409); resposta de Guerreiro(a) que já joga por outra equipe na mesma partida
(409); pergunta fora do corpus (200, com a recusa explicada no corpo); troca recusada por item
inativo ou sem lastro, sem estoque, comunidade divergente ou saldo insuficiente (422, uma
condição por vez); troca registrada por persona que não é Mestre (403); entrega da produção sem
nenhuma forma ou com mais de uma ao mesmo tempo, ou sem atividade corrente declarada (422); leitura
do áudio ou da foto da produção indisponível — o modelo não respondeu a tempo ou fora do formato
esperado (**503**, sem gravar nada, para a equipe reenviar; a entrega em texto nunca recebe este
erro, porque a transcrição é o próprio texto digitado).

## 10. Requisitos não funcionais

- Web App responsivo **Mobile First**, com alto contraste e poucos elementos por tela — ele é
  operado de pé, na porta da aula.
- Registro de presença de Guerreiro(a) conhecido em **poucos segundos**: a fila na porta é o
  limite prático, e a confirmação humana é a saída quando o reconhecimento demora.
- Funcionamento em **aparelho modesto e rede instável**, com fila local de presença.
- Uso em **aparelho compartilhado** do ponto de apoio: nenhum dado do atendimento anterior
  permanece na tela, e a aplicação volta sozinha ao início.
- **Um aparelho por equipe**, dois no mínimo na aula, com troca rápida de sessão do
  Guerreiro(a) — é o mesmo aparelho do onboarding, em outro caminho.
- **Sincronização em tempo real** na partida de quiz, com desempate por ordem de chegada da
  resposta no servidor e tolerância a rede instável.
- Modalidade áudio em **pt-BR**, com captação e reprodução via
  `navigator.mediaDevices.getUserMedia`, reconhecimento de fala e síntese de voz — mesma base
  técnica do Robô Educa.
- Acessibilidade no piso do documento 15 — **WCAG 2.2 AA**. A modalidade áudio atende quem
  ainda não lê com fluência e pessoas com deficiência visual; a modalidade chat atende sala
  barulhenta e quem prefere digitar.
- Linguagem simples, adequada a criança de 6 anos, sem jargão e sem termo em inglês.
- Filtros de segurança de conteúdo no nível mais restritivo em toda interação da IA.
- Código aberto.

## 11. LGPD e proteção da criança

| Dado coletado                         | Finalidade                                     | Base legal                   | Retenção                                                   | Quem acessa                           |
| ------------------------------------- | ---------------------------------------------- | ---------------------------- | ---------------------------------------------------------- | ------------------------------------- |
| Imagem captada                        | Gerar o _template_ biométrico no aparelho      | consentimento do responsável | descartada na geração, sem sair do aparelho                | ninguém: não trafega nem é persistida |
| _Template_ biométrico                 | Presença e autenticação                        | consentimento do responsável | vínculo + 30 dias; 5 dias a pedido                         | ninguém: só a comparação interna      |
| Descritor da medição do limiar        | Calibrar o limiar de comparação                | consentimento do responsável | descartado no ato da comparação, sem sair do aparelho      | ninguém: não trafega nem é persistido |
| Nome                                  | Identificação interna                          | consentimento                | enquanto durar o vínculo                                   | gestão e responsável                  |
| Nick e forma de tratamento            | Identidade pública                             | consentimento                | enquanto durar o vínculo                                   | qualquer visitante                    |
| Data de nascimento ou idade           | Faixa etária e nível da atividade              | consentimento                | enquanto durar o vínculo                                   | gestão e responsável                  |
| Características do avatar             | Geração do avatar público                      | consentimento                | enquanto durar o vínculo                                   | qualquer visitante                    |
| Áudio ou texto da conversa            | Conduzir o cadastro                            | consentimento                | descartado ao fim do atendimento                           | ninguém depois do atendimento         |
| Produção da missão (foto e áudio)     | Ler o que a equipe produziu e devolver retorno | consentimento                | **descartados na leitura**; ficam transcrição e devolutiva | gestão e Mestre da turma              |
| Áudio da pergunta ao assistente       | Gerar a transcrição                            | consentimento                | descartado assim que transcrito                            | ninguém: não é persistido             |
| Transcrição da consulta ao assistente | Melhorar o conteúdo e auditar o uso da IA      | consentimento                | enquanto durar o vínculo                                   | gestão e Mestre da trilha             |
| Termo assinado (digitalização)        | Prova do consentimento                         | obrigação legal              | permanente                                                 | gestão e responsável                  |
| Presença                              | Registro da participação                       | consentimento                | enquanto durar o vínculo                                   | gestão e responsável                  |

- **Consentimento**: termo impresso, assinado pelo responsável presente no encontro, antes da
  captura. A aplicação grava data, hora e quem testemunhou; a gestão anexa a digitalização.
- **Alternativa para quem recusar**: nick mais confirmação do Mestre ou do Admin, no encontro,
  tanto para registrar presença quanto para entrar nas aplicações. Recusar biometria nunca
  significa ficar de fora — e a conversa de cadastro diz isso com essas palavras.
- **Aviso visível**: a tela inicial e a tela de captura indicam, de forma discreta, o que está
  sendo coletado, com um caminho para a área detalhada sobre destino e uso de cada dado.
  A **medição do limiar** consta dessa área: ela abre a câmera, e quem opera precisa saber
  disso tanto quanto a criança e o responsável.
- **Pedido de acesso, correção ou exclusão**: a aplicação não os atende — ela informa que o
  canal é o responsável, pela App 07, e que o prazo de resposta é de 7 dias.
- **A imagem não trafega**: o descritor é gerado no navegador do próprio aparelho, e só ele é
  enviado. A rede não carrega rosto de criança, e nenhum registro do núcleo pode conter um.
- A imagem **nunca** é exibida: não vira avatar, não vai para a vitrine, não aparece em ranking
  e não é mostrada a outro Guerreiro(a).
- **Nada da aula é escutado**: o microfone abre por ação do Guerreiro(a) e fecha ao fim da fala.
  Não há captação do áudio ambiente nem transcrição da conversa da turma — o antigo Modo
  Ouvinte saiu do produto, e com ele a pendência de base legal para gravar sala com menores.
- Nas telas de equipe, o Guerreiro(a) vê os colegas **por avatar e nick**, nunca por nome ou
  qualquer outro dado pessoal.

## 12. Critérios de aceite e métricas

- Fora da janela de qualquer aula agendada, a aplicação não abre e explica por quê em uma frase.
- Com duas aulas presenciais vigentes em comunidades diferentes, a aplicação pergunta uma única
  vez e não repete a pergunta no restante da sessão de trabalho.
- Em aparelho sem câmera, a aplicação bloqueia só a captura da imagem, orienta a trocar de
  aparelho e conclui o cadastro ativo e sem imagem, pelo caminho da criança sem responsável.
- Cadastro concluído com as respostas dadas fora de ordem chega ao mesmo resultado do cadastro
  com as respostas na ordem.
- Nick já existente é recusado antes da conclusão, e as variações sugeridas são aceitas.
- Data de nascimento que resulte em idade fora de 6 a 16 anos não cria cadastro.
- Cadastro criado sem o responsável fica **ativo e sem _template_**, e a captura acontece depois,
  quando o responsável aprova.
- Tentativa de captura sem consentimento registrado é recusada, com mensagem em linguagem simples.
- A medição do limiar mostra a distância entre duas capturas e, ao mostrá-la, já descartou a
  segunda: em nenhum momento há mais de um descritor de referência guardado, e nenhuma requisição
  sai do aparelho durante a medição.
- Sobre Guerreiro(a), a medição só é oferecida dentro do onboarding, depois de o
  consentimento ter sido registrado naquela mesma sessão; fora dele, a bancada mede apenas
  quem opera, e nenhum caminho da aplicação abre a câmera sobre criança sem termo.
- Nenhuma requisição do App 01 carrega imagem de criança: o que sai do aparelho é o descritor,
  e a fotografia não aparece em corpo de requisição nem em registro de erro.
- A ordem prova de vivacidade e depois descritor é garantida no aparelho, pelo código da Human;
  a garantia de que o descritor veio de um rosto presente é também presencial — aula agendada,
  aparelho do ponto de apoio e Mestre ou Admin na sala —, porque o núcleo não tem como
  reconferi-la.
- Concluída a captura, a fotografia original não existe em lugar nenhum — nem no aparelho, nem
  no servidor, nem em log.
- Guerreiro(a) conhecido tem a presença registrada em poucos segundos, informando só o nick e
  olhando para a câmera.
- Segunda passagem do mesmo Guerreiro(a) no mesmo encontro não cria segunda presença.
- Imagem não reconhecida não revela se o nick existe, e a confirmação do Mestre registra a
  presença com o nome de quem confirmou.
- Com a rede desligada, a presença confirmada pelo Mestre entra na fila e aparece na App 03
  depois da sincronização, com a hora em que a criança chegou.
- Com a rede desligada, a tentativa de cadastro novo é recusada com aviso, e nenhuma imagem é
  gravada no aparelho.
- Nenhuma tela mostra dado do atendimento anterior depois que a aplicação volta ao início.
- A tela inicial oferece os dois caminhos, e quem escolhe trilhas sem sessão aberta é levado à
  entrada por nick e imagem, não ao cadastro.
- Equipe formada por um Guerreiro(a) aparece para os demais aparelhos da aula em segundos.
- A sexta pessoa que tenta entrar na equipe é recusada com mensagem em linguagem simples, e o
  segundo familiar de 17 anos ou mais também.
- Guerreiro(a) em duas equipes no encontro joga a partida por uma só, e a tentativa de responder
  pela outra é recusada.
- Encerrada a aula, a equipe é fechada: o encontro seguinte começa sem equipe formada, e o que
  ela realizou continua no histórico de cada integrante.
- Pergunta fora do corpus recebe recusa explicada, e pergunta de tarefa escolar é encaminhada à
  App 05 sem resposta aqui.
- Terminada a fala, o microfone fecha: com o assistente parado, nada é captado da sala.
- Em partida de quiz, a equipe responde uma vez; a segunda tentativa é recusada, e a rede caída
  no meio da pergunta não impede a equipe de continuar.
- Fora do momento de troca aberto pelo Mestre, o catálogo avulso não é oferecido em tela alguma.
- Troca com saldo insuficiente é recusada com a diferença dita em pontos, e o item sem estoque
  não aparece.
- Feita a troca, o saldo disponível cai exatamente o preço do item e o acumulado não se altera.

**Hipótese sustentada:** o App 01 é o instrumento de medida de **H1** (documento 10) — quantos
Guerreiros e Guerreiras se cadastram e com que frequência voltam. Ele passa a medir cadastros
por encontro, presenças por Guerreiro(a) e a taxa de identificação automática contra confirmação
humana — esta última é o número que diz se a entrada por imagem funciona na prática.

## 13. Decisões tomadas neste PRD

| Decisão                                                                                                          | Gravada em       | Linha do doc 09                                                       |
| ---------------------------------------------------------------------------------------------------------------- | ---------------- | --------------------------------------------------------------------- |
| Fotografia original apagada assim que o _template_ é gerado                                                      | 03 §3.3          | Já decididos                                                          |
| _Template_ gerado no aparelho pela biblioteca Human — vivacidade e depois descritor                              | 03 §3.3          | Já decididos                                                          |
| Só o descritor trafega; a comparação continua no núcleo, que nunca devolve o _template_                          | 03 §3.3          | Já decididos                                                          |
| _Template_ guardado enquanto durar o vínculo, excluído ao fim dele ou a pedido                                   | 03 §3.3          | Já decididos                                                          |
| Consentimento biométrico em termo impresso assinado, com testemunha e anexo pela gestão                          | 03 §3.3          | Já decididos                                                          |
| Nick único em toda a plataforma, com sugestão de variações no cadastro                                           | 02 §1            | Já decididos                                                          |
| Rede fora: presença na fila local; cadastro e reconhecimento exigem rede                                         | 03 §3.4          | Já decididos                                                          |
| App 02 incorporado ao App 01, que passa a ser a aplicação da aula presencial                                     | 03 §§2.1, 3, 4   | Já decididos                                                          |
| Modo Ouvinte removido do produto; a aplicação não capta o áudio ambiente da aula                                 | 03 §4            | Já decididos                                                          |
| Limiar de comparação calibrado no aparelho do encontro, pela própria App 01, sob o mesmo termo                   | 03 §3.3          | Bancada de calibração do limiar na App 01                             |
| Troca de pontos extras por recompensa avulsa, presencial, no encerramento do encontro                            | 02 §8.2          | Troca de pontos extras por recompensa avulsa                          |
| Entrega no ato da troca, com baixa no livro-razão e sem reserva                                                  | 02 §8.2          | Troca de pontos extras por recompensa avulsa                          |
| Debita o saldo disponível; o acumulado de pontos extras não muda                                                 | 11 §5            | Troca de pontos extras por recompensa avulsa                          |
| `RF-04-49` é garantia da App 01, não regra que o núcleo verifica                                                 | 02 §8.2          | Janela de troca da recompensa avulsa                                  |
| Equipe formada pelos próprios Guerreiros e Guerreiras, válida para aquela aula                                   | 02 §5            | Já decididos                                                          |
| Uma única equipe por Guerreiro(a) na partida de Quiz ao Vivo                                                     | 02 §5, 05 §5     | Já decididos                                                          |
| Resposta do Quiz ao Vivo enviada pelo App 01, não mais pela App 05                                               | 05 §5            | Já decididos                                                          |
| App 05 como aplicação das aulas remotas e do uso cotidiano                                                       | 03 §7            | Já decididos                                                          |
| Papel de cada integrante declarado na formação da equipe, valendo para o encontro                                | 02 §5            | Papel de cada integrante na equipe                                    |
| Sessão de trabalho do aparelho é a janela da aula agendada                                                       | 03 §3.2          | Sessão de trabalho do aparelho da aula                                |
| Aviso da exclusão do _template_ na App 07, com a data                                                            | 03 §9            | Aviso da exclusão do _template_ biométrico                            |
| Reescrita por IA opera no App 01 mesmo com um integrante desligado                                               | 03 §7.1          | Personalização por IA no aparelho da equipe                           |
| Não existe rota de conferência de nick do onboarding; a recusa da gravação devolve as variações de alcance total | 02 §1            | Busca por nick e exibição pública                                     |
| Confirmação humana recebe o nick, nunca um identificador de persona                                              | 02 §1            | Busca por nick e exibição pública                                     |
| Faixa de 6 a 16 anos exigida na regra do núcleo, retroativa ao caminho da gestão                                 | 09 §1            | Faixa etária do Guerreiro(a) retroativa ao caminho da gestão          |
| Responsável mínimo e vínculo cadastrados pelo App 01 no ato do encontro, com grau de parentesco (`RF-04-60`)     | 09 §1            | Cadastro do responsável no ato do encontro                            |
| O responsável mínimo é o nome, e só — sem e-mail, credencial nem digitalização do termo                          | 09 §1            | O responsável mínimo é o nome, e só                                   |
| A versão do termo é carimbada pelo núcleo, nunca recebida do cliente                                             | 09 §1            | A versão do termo é carimbada pelo núcleo                             |
| Sem câmera, o onboarding continua — só a captura fecha                                                           | 09 §1            | Sem câmera, o onboarding continua                                     |
| Quem escreve a presença por reconhecimento é a sessão de trabalho do aparelho, sem confirmador                   | 09 §1            | Quem escreve a presença por reconhecimento                            |
| Presença já registrada é devolvida sem erro, no lugar do 409; quem avisa é a aplicação                           | 09 §1            | Presença já registrada não é erro                                     |
| Aparelho aberto por Admin não oferece o momento de troca — a troca é ato do Mestre                               | 09 §1            | Troca por recompensa avulsa exige Mestre na sessão de trabalho        |
| A troca é escrita sob a sessão de trabalho, com o Guerreiro(a) vindo da sessão aninhada                          | 09 §1            | A troca é escrita sob a sessão de trabalho do aparelho                |
| Equipe da trilha formada **e** homologada na App 01, no mesmo aparelho                                           | 02 §5            | Onde a equipe da trilha é formada e homologada                        |
| A produção entregue no App 01 é da equipe — um registro só, válido para todos os integrantes                     | 02 §5, 03 §4.2   | A produção entregue no App 01 é da equipe                             |
| A fatia 9 entrega a `ProducaoDaMissao` inteira; a fatia 7 do PRD-05 só acrescenta a porta individual             | PRD-05 §8        | A fatia 9 do PRD-04 entrega a `ProducaoDaMissao` inteira              |
| O corpus do assistente é a missão da atividade corrente e as de posição anterior na trilha, nunca uma à frente   | 03 §4.2          | O corpus do assistente de trilhas é a missão corrente e as anteriores |
| Confirmação de identidade exige o PIN de 4 dígitos de quem confirma; sem rede, conferido no aparelho             | 03 §§1.1, 3.4    | Confirmação de identidade no encontro exige o PIN do adulto           |
| Presença e equipes em caminhos separados; equipes exige presença; equipe com nome único e trocável               | 02 §5, 03 §§3, 4 | Presença e equipes em caminhos separados, e a equipe com nome         |

A decisão do consentimento em papel acrescentou a **testemunha** e o **anexo do termo** ao
`Consentimento` do PRD-01, e o acompanhamento do anexo pendente à App 03 (PRD-02).

A fusão das duas aplicações moveu para cá a `RespostaDeQuiz`, que estava no PRD-05, e trouxe a
`Equipe` — antes escrita apenas pela App 03 — para o aparelho da aula. A `ConsultaAoAssistente`
nasce aqui e serve também ao apoio escolar da App 05.

As duas linhas sobre nick não são decisão nova: são o PRD alcançando a fonte. A v5 deste PRD é
anterior à decisão de `nick-de-adulto` (documento 09, 2026-08-21), que fechou o oráculo de nick
de Guerreiro(a) para qualquer um que pergunte, credenciado ou não — a §9 corrige as duas rotas
que ainda o contradiziam.

As cinco linhas seguintes são decisão nova do fundador, em 2026-08-24: as duas primeiras na
change `cadastro-do-guerreiro-no-encontro` — a faixa etária passa a valer também para o caminho
da gestão, e o responsável mínimo passa a ser cadastrado pelo App 01 no ato do encontro —, e as
três últimas na change seguinte, `responsavel-consentimento-e-captura-da-imagem`, que entrega o
código de todas as cinco: o conteúdo do responsável mínimo, a versão do termo carimbada pelo
núcleo e a falta de câmera que fecha só a captura.

As duas linhas seguintes também são decisão nova do fundador, em 2026-08-24, entregues pela
change `entrada-por-reconhecimento-e-falha-de-identificacao`: quem escreve a presença por
reconhecimento é a sessão de trabalho do aparelho, sem virar confirmadora, e a presença já
registrada é devolvida sem erro, com a aplicação — não o núcleo — avisando a criança.

As duas linhas seguintes são decisão nova do fundador, em 2026-08-25, entregues pela change
`troca-por-recompensa-avulsa-no-encontro`: a troca só é oferecida com Mestre na sessão de
trabalho — Admin não recebe o controle —, e o registro sai sob a sessão de trabalho do
aparelho, com o Guerreiro(a) identificado pela sessão aninhada, nunca por nick digitado.

As duas linhas seguintes são decisão nova do fundador, em 2026-08-30, entregues pela change
`equipe-da-trilha-e-producao-da-missao`: a entrega da produção no encontro é sempre da equipe,
num registro só que alcança todos os integrantes, e a `ProducaoDaMissao` nasce completa nesta
fatia — a fatia 7 do PRD-05 só acrescenta a porta individual do Guerreiro(a) sobre a entidade já
de pé.

A última linha é decisão nova do fundador, em 2026-08-30, entregue pela change
`assistente-de-trilhas-fila-local-e-aviso-de-coleta`: o corpus fechado do §4.2 do documento 03
não dizia quais missões alcança, e passa a ser a missão da atividade corrente da equipe e as de
posição anterior na mesma trilha.

A linha da **bancada de calibração** é decisão nova do fundador, em 2026-09-17, elicitada em
`/opsx:explore`: o limiar em produção veio da convenção do `face-api.js`, de descritor
normalizado de 128 posições, que não vale para a escala da biblioteca Human. Medir exige
capturar no aparelho do encontro, e a tela **permanece** depois da calibração, como
ferramenta de diagnóstico do Mestre — é por permanecer que ela vira requisito, e não código
de apoio de uma change.

As linhas do **limiar por ponto de apoio** são decisão nova do fundador, em 2026-09-18,
elicitada em `/opsx:explore`: o limiar deixa de ser parâmetro de implantação, único para a
plataforma, e passa a ser dado medido de cada espaço — a câmera e a luz diferem de um ponto de
apoio para outro, e um valor só nasce errado para o segundo. A medição passa a correr em duas
séries porque é a folga entre elas que diz se existe limiar viável; sem folga, não há número
certo a gravar. Ponto de apoio sem limiar medido não reconhece ninguém, e é a App 03 que torna
essa ausência visível — sem ela, a decisão criaria mais uma falha silenciosa neste mesmo
caminho.

A linha do **PIN de confirmação** é decisão nova do fundador, em 2026-09-23, elicitada em
`/opsx:explore`: o botão "Chamar Mestre ou Admin" só trocava de tela, e a confirmação saía com o
token de quem destravou o aparelho — qualquer pessoa digitava o nick de outra criança, entrava em
equipe e pontuava por ela. O PIN prova que o adulto está ao lado da criança no ato.

A linha dos **caminhos separados** é decisão nova do fundador, em 2026-09-23, elicitada em
`/opsx:explore`: a presença levava direto às equipes, e quem voltava ao aparelho esbarrava na
presença já registrada. O nome da equipe já constava da §5.7 e da §8, mas não da §6 — por isso
nenhuma fatia o entregou; a decisão fixa o tamanho, a unicidade e a troca.

### Decisões de 2026-09-25

Quatro decisões novas do fundador, elicitadas em `/opsx:explore` sobre o App 01.

| Decisão                                                                    | O que ela resolve                                                                                                                                                                                                                      |
| -------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **O percurso do Guerreiro(a) entra no encontro** (`RF-04-72`)              | Quem registra presença e não vai formar equipe não tinha, no aparelho da aula, caminho até a própria trilha — o percurso individual vivia só na App 05, usada em casa                                                                  |
| **A sondagem e o desbloqueio acontecem no encontro** (`RF-04-73`)          | A sondagem abre a trilha ao ser respondida (documento 11): sem respondê-la ali, a criança veria o primeiro passo do percurso e não poderia dá-lo. Pesou mais quem **não tem aparelho em casa**                                         |
| **A saída do aparelho existe, na tela inicial, com PIN** (`RF-04-71`)      | Era a única das seis aplicações sem saída da sessão, e fechá-la exigia limpar o armazenamento do navegador à mão. Só na tela inicial, porque a criança no meio do atendimento derrubaria a sessão do Mestre                            |
| **A bancada de medição exige o PIN de quem abriu o aparelho** (`RN-04-41`) | Ela grava o limiar que decide se o reconhecimento confere naquele ponto de apoio, e abria com a sessão de trabalho e mais nada — sem adulto no ato, a mesma lacuna que o `RN-04-37` fechou na confirmação                              |
| **A inscrição em trilha acontece no encontro** (`RF-04-74`)                | Completa a decisão da sondagem: sem inscrição não há sondagem a responder, e a criança **sem aparelho em casa** seguiria sem começar trilha alguma. Mesmo precedente da troca por recompensa, que é desta aplicação por ser presencial |

Três recortes acompanham as decisões, e ficam registrados para não voltarem à pauta:

- A **entrega individual da produção** fica fora do encontro. A entrega por **equipe** do
  `RF-04-45` já é desta aplicação, e duas entregas sobre a mesma missão exigiriam regra que
  nenhum documento declara. É o único dos atos individuais da trilha que não entra: inscrição,
  sondagem e desbloqueio entram.
- O percurso mostra a **missão atual e a seguinte trancada**, não a lista inteira, e não classifica
  missão como realizada — é o mesmo recorte que a App 05 já atende.
- O PIN dos dois atos novos é conferido **no aparelho**, contra o verificador que a sessão de
  trabalho já guarda: criar porta no núcleo que confira PIN sozinho foi descartado. A
  exigência é, portanto, **da tela** — o núcleo segue guardando a gravação do limiar pela
  permissão de quem grava.

### Decisões de 2026-11-12

Decisão do fundador de 2026-11-12, elicitada em `/opsx:explore`: a **customização do kit
recebido** passa a ser fonte de ponto extra (documento 11 §5; linha "Customização do kit
recebido" do documento 09). Nesta aplicação ela entra pelo registro no percurso da criança
(`RF-04-80`) e pela fila do Mestre da aula (`RF-04-81` a `RF-04-83`), no molde da entrega da
recompensa de marco: o julgamento compara o kit real com o registro, e por isso é sempre
presencial — a App 09 não tem essa fila. Na mesma decisão, a validação da conservação do bem
recebido (`RF-09-113`) passa da App 09 para essa fila (`RF-04-84`): o Mestre escolhe ali, por
item, conservação ou customização.

### Decisões de 2026-12-14

Decisão do fundador de 2026-12-14, em `/opsx:explore` (linha "O desafio prático é uma atividade
da missão" do documento 09): o prático passa a ser uma atividade da missão e, em equipe, é
sempre presencial; a comprovação entregue pelo aparelho da equipe vale pela equipe da aula, e o
cumpriu, para cada integrante presente (`RF-04-85`, `RN-04-43`).

## 14. Pendências que permanecem

- **Roteiro final da conversa**: este PRD fixa os dados obrigatórios, a ordem livre e as
  confirmações; o texto exato das falas da IA é escrito na implementação e validado com o Mestre
  fundador antes da primeira turma.
- **Termo de consentimento**: a redação do documento impresso precisa existir antes da primeira
  aula com onboarding.
- **Entrega em duas etapas**: o caminho do onboarding é da onda 2; o caminho das equipes só
  opera com trilha, conteúdo e banco de perguntas publicados na App 09 (PRD-09) e com a
  condução da partida na App 03 (PRD-02) — o que a fase 3 do piloto já pressupõe.
- **Comportamento do assistente por voz em sala barulhenta**, com a alternativa por texto sempre
  disponível.
- **Falha de sincronização da fila local no painel do dia** (§5.6.5): a fila é estado do
  aparelho, que o núcleo nunca vê; nas fatias 10 a 12 o que falha fica visível só ao Mestre
  presente, no próprio aparelho. Listá-la no painel exigiria requisito e rota novos.
- **Etiqueta de IA e nota de transparência do assistente de trilhas** (documento 03 §7.1): a
  resposta do assistente sai sem a etiqueta até a fatia do PRD-03 que entregar a nota de
  transparência da vitrine.

Quatro saíram desta lista. Três foram decididas e gravadas na §13: o **papel de cada
integrante**, declarado na formação da equipe; a **sessão de trabalho do aparelho**, que é a
janela da aula agendada; e a **forma do aviso** da exclusão do _template_, que acontece na App
07, com a data. A quarta é o **peso dos modelos da Human**, resolvido pela pré-carga ao fundo do
`RF-04-75`.

## 15. Rastreabilidade

| Requisito               | Origem                                                             |
| ----------------------- | ------------------------------------------------------------------ |
| `RF-04-01`, `RF-04-06`  | 03 §3.2 (tela inicial e interação cognitiva), 06 §3                |
| `RF-04-02` e `RF-04-03` | 02 §1 e 03 §3.2 (comunidade vinda da aula agendada)                |
| `RF-04-04` e `RF-04-05` | 03 §3.2 (condição de funcionamento)                                |
| `RF-04-75`              | 03 §§3.2, 3.4 (aparelho modesto, poucos segundos)                  |
| `RF-04-76`              | 02 §4 (as seis formas de entrega), servindo o `RF-05-91`           |
| `RF-04-85`, `RN-04-43`  | 11 §2.2 (o prático em equipe, entregue pela equipe da aula)        |
| `RF-04-77`              | 03 §4 (a janela da sondagem), servindo o `RF-05-97` e o `RF-05-98` |
| `RF-04-78`              | 11 §2.2, servindo o `RF-05-99`, o `RF-05-100` e o `RF-05-101`      |
| `RF-04-79`              | 11 §2.2 (os materiais da missão), servindo o `RF-09-140`           |
| `RF-04-07`              | 03 §3.2 (dados coletados), 02 §9, 15 §7 (avatar)                   |
| `RF-04-08`              | 02 §1 (nick único)                                                 |
| `RF-04-09`              | 02 §1 (faixa de 6 a 16 anos)                                       |
| `RF-04-10`              | 02 §1 (vínculo obrigatório à comunidade)                           |
| `RF-04-11` a `RF-04-14` | 03 §3.3 (consentimento, minimização e retenção)                    |
| `RF-04-15` e `RF-04-16` | 03 §3.2 (criança sem o responsável)                                |
| `RF-04-17` a `RF-04-19` | 03 §3.2 (registro de presença)                                     |
| `RF-04-20` a `RF-04-22` | 03 §§1.1, 3.2 (falha de identificação e alternativa)               |
| `RF-04-23` a `RF-04-25` | 03 §3.4 (rede instável e fila local)                               |
| `RF-04-26`              | 03 §12 (aviso visível e área detalhada)                            |
| `RF-04-27` e `RF-04-28` | 03 §3 (onboarding contínuo em aparelho compartilhado)              |
| `RF-04-29`              | 03 §1.1 (entrada por nick e imagem)                                |
| `RF-04-30` a `RF-04-34` | 02 §5 e 03 §4.1 (equipes formadas na aula)                         |
| `RF-04-67` e `RF-04-68` | 03 §§3, 4 (presença e equipes em caminhos separados)               |
| `RF-04-69` e `RF-04-70` | 02 §5 (nome da equipe)                                             |
| `RF-04-35`              | 11 §2 (anatomia da trilha), 03 §4.2                                |
| `RF-04-61` e `RF-04-62` | 02 §5 (equipe da trilha formada e homologada no encontro)          |
| `RF-04-45` a `RF-04-47` | 11 §2.2 (produção e devolutiva), 03 §§4, 12.2                      |
| `RF-04-36` a `RF-04-40` | 03 §§4.2, 7 (assistente, corpus fechado e áudio)                   |
| `RF-04-41` a `RF-04-44` | 05 §5 (regras da partida de Quiz ao Vivo)                          |
| `RF-04-58`              | 03 §3.4 (rede instável)                                            |
| `RF-04-48`              | 03 §3.3 (_template_ gerado no aparelho)                            |
| `RF-04-49` a `RF-04-57` | 02 §8.2 (recompensa avulsa) e 11 §5 (saldo e troca)                |
| `RF-04-60`              | 09 §1 (responsável mínimo no ato do encontro), 03 §3.3             |
| `RF-04-63`              | 03 §3.3 (calibração do limiar no aparelho do encontro)             |
| `RF-04-66` e `RN-04-35` | 03 §3.3 (limiar medido por ponto de apoio)                         |
| `RF-04-64` e `RF-04-65` | 03 §3.3 (visor ao vivo, imagem capturada nunca exibida)            |
| `RN-04-36`              | 03 §1 (erro declarado pelo núcleo chega como ele é)                |
| `RN-04-37` e `RN-04-38` | 03 §§1.1, 3.4 (PIN de confirmação do adulto)                       |
| `RF-04-71` e `RN-04-41` | 03 §§1.1, 3 (saída do aparelho e PIN nos atos do adulto)           |
| `RF-04-72` e `RF-04-73` | 03 §3 (percurso, sondagem e desbloqueio no encontro)               |
| `RF-04-74`              | 03 §3 e 11 §2 (inscrição na trilha no encontro)                    |
| `RF-04-80` a `RF-04-83` | 11 §5 e 02 §4 (customização do kit recebido)                       |
| `RF-04-84`              | 11 §5 (conservação do bem recebido), servindo o `RF-09-113`        |
