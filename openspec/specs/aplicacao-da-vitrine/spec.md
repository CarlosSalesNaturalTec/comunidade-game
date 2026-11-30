# aplicacao-da-vitrine Specification

## Purpose
A App 06 é a cara pública do projeto e a raiz do domínio da plataforma: a única superfície que
qualquer pessoa alcança sem se identificar, e que por isso não guarda nada de quem visita. Esta
capacidade cobre como a vitrine se apresenta sem login nem cadastro, como ela se identifica ao
núcleo mantendo o visitante anônimo, o que ela deliberadamente não faz — cookie, rastreador,
publicidade, preferência de visitante e autenticação —, os três recortes de leitura como
navegação e o botão "Entrar", que encaminha cada persona à aplicação dela.

## Requirements

### Requirement: A vitrine é pública, abre na raiz do domínio e não tem área restrita

A App 06 SHALL abrir inteira **sem login e sem cadastro**, servida na **raiz do domínio** da
plataforma. NEVER SHALL oferecer tela de cadastro, de área restrita ou de sessão própria, e
NEVER SHALL escrever qualquer coisa sobre um Guerreiro(a). (`RF-03-01`, `RN-03-01`)

#### Scenario: Visitante abre a vitrine

- **WHEN** alguém abre o endereço da raiz do domínio
- **THEN** a vitrine se apresenta inteira, sem pedir login nem cadastro

#### Scenario: Não há área restrita por onde entrar

- **WHEN** o visitante percorre a vitrine
- **THEN** nenhuma tela oferece cadastro, área restrita ou sessão da própria vitrine

### Requirement: A abertura tem herói, com ilustração em primeiro plano

A abertura da vitrine SHALL apresentar, antes das seções, um **herói** com a ilustração
do elenco em primeiro plano, a frase que diz o que o projeto é, e as ações que a vitrine
já oferece — "Quero apoiar" e "Entrar". NEVER SHALL oferecer ação que a vitrine não
tenha em outra tela.

O "Entrar" da vitrine é **do herói, e só dele**: nenhuma outra tela pública o apresenta, e
o cabeçalho NEVER SHALL trazer um segundo. Dois botões de mesmo nome na mesma tela não
acrescentam ação alguma e atrapalham quem navega por leitor de tela (decisão do fundador de
2026-10-10).

As duas ações SHALL ser apresentadas como um **par de iguais**: lado a lado, de mesma
altura, mesma forma e mesmo peso, distinguidas **por cor e por rótulo**, nunca por
tamanho. A distinção NEVER SHALL se apoiar só na cor — o rótulo de cada uma já a carrega.
Qual cor cada uma recebe é do documento 15 §3.2, e não deste requisito.

O que o herói comunica NEVER SHALL depender da ilustração: some a ilustração — rede
fora, preferência do aparelho —, e a frase e as ações continuam de pé. A ilustração
NEVER SHALL entrar no caminho crítico da tela nem exigir recurso de domínio de terceiro.

A ilustração SHALL ser uma **composição**, e não quatro figuras em qualquer ordem: os dois
estudantes nas extremidades, e ao centro o professor ao lado da criatura que a mão dele
indica. A ordem NEVER SHALL mudar sem que a razão mude junto — o gesto do professor aponta
para o vazio se a criatura sair do lado dele. As quatro SHALL aparecer **inteiras**, sem
corte nem redução de uma em relação às outras, do celular modesto ao aparelho largo.
(documento 15 §§1, 3.2, 4, 6, 13.6; `RF-03-01`, `RF-03-51`, `RF-03-58`, `RN-03-21`)

#### Scenario: A abertura apresenta o herói antes das seções

- **WHEN** a raiz do domínio é aberta
- **THEN** o herói aparece antes da primeira seção, com a frase do projeto e as ações
  "Quero apoiar" e "Entrar"

#### Scenario: O "Entrar" do herói é o único da tela

- **WHEN** a abertura é apresentada
- **THEN** existe exatamente um "Entrar" na tela, o do herói, e o cabeçalho não traz
  nenhum

#### Scenario: As duas ações se leem como um par de iguais

- **WHEN** o herói é apresentado
- **THEN** "Quero apoiar" e "Entrar" aparecem lado a lado, de mesma altura, forma e
  peso, e cada uma se identifica pelo próprio rótulo, sem depender da cor

#### Scenario: Sem a ilustração, a abertura continua inteira

- **WHEN** a ilustração do herói não carrega
- **THEN** a frase e as duas ações continuam visíveis e acionáveis

#### Scenario: O herói não oferece ação que a vitrine não tenha

- **WHEN** o herói é apresentado
- **THEN** cada ação dele é uma que a vitrine oferece em outra tela, e nenhuma outra

#### Scenario: O herói não busca recurso de terceiro

- **WHEN** a abertura é servida
- **THEN** nenhuma requisição sai para domínio que não seja o próprio

#### Scenario: A composição põe o professor ao lado da criatura que ele indica

- **WHEN** a ilustração do herói é apresentada
- **THEN** o professor ocupa a posição vizinha à da criatura, do lado para onde a mão dele
  aponta, e os dois estudantes ficam nas extremidades

#### Scenario: As quatro figuras aparecem inteiras, em qualquer largura de tela

- **WHEN** a abertura é aberta num visor estreito de celular ou num aparelho largo
- **THEN** as quatro figuras cabem na largura disponível, nenhuma é cortada na borda e a
  tela não ganha rolagem horizontal

#### Scenario: Quem lê por leitor de tela ouve o elenco na ordem em que ele aparece

- **WHEN** a ilustração é alcançada por leitor de tela
- **THEN** ela é anunciada uma vez, como um grupo só, nomeando as quatro figuras na mesma
  ordem em que aparecem na tela

### Requirement: O institucional é servido em HTML real, e a vitrine sai como arquivo estático

A App 06 SHALL ser publicada como **saída estática**, sem runtime de servidor, e cada
endereço institucional — a abertura, a área detalhada de coleta, a porta do convite e as
seções publicadas — SHALL ser servido com **o conteúdo já no documento**, legível por
quem não executa script. O conteúdo SHALL ser o publicado na App 03 no momento da
publicação do site.

O endereço que não corresponde a arquivo publicado SHALL continuar sendo atendido pela
aplicação no aparelho, sem erro de servidor: nenhum endereço público hoje alcançável
SHALL deixar de responder. (PRD-03 §10, `RF-03-01`, `RF-03-45`, `RF-03-52`, documento 03
§1, princípio 13)

#### Scenario: A abertura chega com conteúdo sem executar script

- **WHEN** a raiz do domínio é buscada por um agente que não executa script
- **THEN** o documento devolvido já traz o conteúdo institucional daquela tela

#### Scenario: A área detalhada de coleta chega com conteúdo sem executar script

- **WHEN** o endereço da área detalhada é buscado por um agente que não executa script
- **THEN** o documento devolvido já traz o que a plataforma coleta, de quem, para quê e
  por quanto tempo

#### Scenario: Endereço sem arquivo publicado continua respondendo

- **WHEN** um endereço público é aberto e não há arquivo publicado para ele
- **THEN** a aplicação no aparelho o resolve e apresenta a tela, sem erro de servidor

### Requirement: Cada endereço público com arquivo publicado é servido por aquele arquivo

A App 06 SHALL servir cada endereço público para o qual exista arquivo publicado com o
documento **daquela rota**, e NEVER SHALL atendê-lo pela casca da página de pessoa. Vale
para os três recortes de leitura, a área detalhada de coleta, a porta do convite, os
dois formulários públicos, a Área do Apoiador Desenvolvedor e a página de cada
comunidade. (PRD-03 §10, `RF-03-15`, `RF-03-25`, `RF-03-26`, `RF-03-42`, `RF-03-52`,
`RF-03-67`)

#### Scenario: Um recorte de leitura abre no endereço próprio

- **WHEN** o visitante abre o endereço de pesquisadores ou de gestores públicos
- **THEN** a tela daquele recorte abre, com as seções que o PRD-03 §5 lhe dá, e nenhuma
  mensagem de endereço não encontrado

#### Scenario: A página da comunidade abre no endereço que o sitemap declara

- **WHEN** um endereço de comunidade listado no `sitemap.xml` é aberto
- **THEN** o documento devolvido é o daquela comunidade, e não o da casca de pessoa

#### Scenario: A casca de pessoa atende só o que não tem arquivo publicado

- **WHEN** um endereço público com arquivo publicado é aberto
- **THEN** a casca de pessoa não o atende, e a etiqueta de não indexar não alcança aquele
  documento

#### Scenario: O endereço público não depende da extensão do arquivo

- **WHEN** o visitante abre um endereço público sem a extensão do arquivo que o serve
- **THEN** a tela abre naquele endereço, que é o mesmo que a canônica e o `sitemap.xml`
  declaram

### Requirement: A página da comunidade sai com casca em HTML real e o painel carregado no aparelho

A página de cada Comunidade Virtual SHALL ser servida com a **casca no documento** —
nome, território e o texto que a descreve —, para que seja indexável, e o **painel do
território** SHALL ser carregado no aparelho a cada visita.

O que o painel apresenta NEVER SHALL vir do documento servido: séries, cobertura da
Agenda 2030, número de vinculados e indicadores SHALL refletir a leitura do núcleo
naquela visita, e nunca o que valia quando o site foi publicado. Enquanto o painel não
chega, a página SHALL declarar que está carregando, e a casca SHALL permanecer legível.
(PRD-03 §10, `RF-03-02`, `RF-03-15`, `RF-03-03`)

#### Scenario: A casca chega sem executar script

- **WHEN** o endereço de uma comunidade é buscado por um agente que não executa script
- **THEN** o documento devolvido traz o nome e o território daquela comunidade

#### Scenario: O painel reflete a leitura da visita, não a da publicação

- **WHEN** uma série do território muda no núcleo depois da publicação do site e o
  visitante abre a página daquela comunidade
- **THEN** o painel apresenta o valor corrente, e nenhum valor da publicação anterior

#### Scenario: A casca permanece legível enquanto o painel carrega

- **WHEN** a página da comunidade abre e a leitura do núcleo ainda não voltou
- **THEN** o nome e o território seguem visíveis, e o painel declara que está carregando

### Requirement: A página de pessoa é carregada no aparelho e nunca é indexada

A página individual de **Guerreiro(a), Mestre e Apoiador** SHALL ser carregada no
aparelho a cada visita, e NEVER SHALL ser servida com o conteúdo já no documento.

Essas páginas SHALL declarar a buscadores que **não devem ser indexadas**, e NEVER SHALL
constar do `sitemap.xml`. A exclusão SHALL valer para o endereço individual, e nunca
para as seções institucionais ou de comunidade.

Para o Guerreiro(a), é o que sustenta a revogação: conteúdo posto no documento na
publicação do site sobreviveria à revogação até a publicação seguinte, contra o
`RF-03-14` e o invariante 12 do documento 99. Para Mestre e Apoiador, é decisão do
fundador de 2026-09-30. (PRD-03 §10, `RF-03-03`, `RF-03-07`, `RF-03-13`, `RF-03-14`,
`RN-03-02`, `RN-03-18`)

#### Scenario: A página de Guerreiro(a) não traz o perfil no documento

- **WHEN** o endereço de um Guerreiro(a) com autorização vigente é buscado por um agente
  que não executa script
- **THEN** o documento devolvido não traz avatar, nick, badges, poderes nem desempenho

#### Scenario: A revogação vale no mesmo instante, sem nova publicação

- **WHEN** o responsável revoga a autorização e alguém abre o endereço direto da página,
  sem que o site tenha sido publicado de novo
- **THEN** a página responde "não encontrado"

#### Scenario: As três páginas de pessoa declaram que não se indexa

- **WHEN** o endereço individual de um Guerreiro(a), de um Mestre ou de um Apoiador é
  buscado
- **THEN** a resposta declara a buscadores que aquele endereço não deve ser indexado

#### Scenario: A exclusão não alcança o institucional nem a comunidade

- **WHEN** um endereço institucional ou de comunidade é buscado
- **THEN** nada na resposta pede que ele deixe de ser indexado

### Requirement: Cada endereço indexável declara título, descrição e canônica próprios

Cada endereço indexável SHALL declarar **título e descrição próprios**, que digam o que
aquela tela é, e **endereço canônico** apontando para ele mesmo. NEVER SHALL haver um
único título para o site inteiro.

O que o endereço declara para compartilhamento SHALL ser o mesmo conteúdo público da
tela, e NEVER SHALL revelar nick, nome ou qualquer dado de Guerreiro(a). (PRD-03 §10,
`RF-03-03`, `RF-03-06`, `RF-03-61`)

#### Scenario: Duas telas indexáveis não repetem o mesmo título

- **WHEN** a abertura e a área detalhada de coleta são buscadas
- **THEN** cada uma declara título e descrição próprios, diferentes entre si

#### Scenario: A prévia de compartilhamento não revela dado de Guerreiro(a)

- **WHEN** um endereço indexável é compartilhado e a prévia é montada
- **THEN** a prévia traz só conteúdo público da tela, sem nick nem nome de Guerreiro(a)

### Requirement: O site declara robots.txt e sitemap.xml, e ambos só alcançam o indexável

A App 06 SHALL publicar, no próprio domínio, um `robots.txt` e um `sitemap.xml`. O
`sitemap.xml` SHALL listar **apenas** os endereços institucionais e de comunidade, e
NEVER SHALL listar endereço individual de pessoa nem endereço de formulário.

Nenhum dos dois SHALL exigir requisição a domínio de terceiro, medir audiência,
identificar visitante ou guardar qualquer coisa no aparelho. (PRD-03 §10, `RF-03-51`,
`RN-03-21`, `RN-03-22`, documento 15 §1, princípio 6)

#### Scenario: O sitemap lista o institucional e as comunidades

- **WHEN** o `sitemap.xml` é buscado e há três comunidades publicadas
- **THEN** ele lista os endereços institucionais e os das três comunidades

#### Scenario: O sitemap não lista pessoa nem formulário

- **WHEN** o `sitemap.xml` é buscado
- **THEN** nenhum endereço individual de Guerreiro(a), Mestre ou Apoiador aparece nele,
  e nenhum endereço de formulário tampouco

#### Scenario: A descoberta não introduz terceiro nem medição

- **WHEN** qualquer tela pública é aberta
- **THEN** nenhuma requisição sai para domínio de terceiro e nada é guardado no aparelho

### Requirement: A vitrine aplica o temperamento Arena do cabeçalho ao rodapé

A App 06 SHALL apresentar toda tela pública no temperamento **Arena**, inclusive o painel
do território e os rankings, e NEVER SHALL reproduzir em tela nenhuma a densidade da
Operação — tabela, lote e painel de declaração são da outra família. A **lista de registros**
das seções de leitura NEVER SHALL contar como essa densidade: ela não tem cabeçalho de coluna,
grade nem coluna que apareça só a partir de uma largura, e a densidade baixa da Arena governa
a tela que **apresenta personagem** — a página individual, onde a carta domina e a tela pede
uma decisão só.

Toda tela pública SHALL trazer a **moldura de fundo de comunidade**: a cor chapada com a
foto da comunidade atrás dela quando houver foto, e **só a cor chapada** quando não
houver. O que a tela comunica NEVER SHALL depender da foto, e os pisos de contraste
SHALL continuar medidos sobre superfície opaca, nunca sobre a fotografia. (documento 15
§§6, 6.3, `RF-03-51`, `RN-03-22`)

#### Scenario: Toda tela pública traz a moldura da Arena

- **WHEN** qualquer tela pública da vitrine é aberta
- **THEN** ela é apresentada dentro da moldura de fundo de comunidade

#### Scenario: Sem foto, a tela é exatamente a mesma

- **WHEN** a comunidade não tem foto escolhida, ou a foto não carrega
- **THEN** a tela apresenta só a cor chapada, e nada do que ela comunica se perde

#### Scenario: A moldura não busca recurso de terceiro

- **WHEN** a moldura é apresentada
- **THEN** nenhuma requisição sai para domínio que não seja o próprio

#### Scenario: A lista de registros não traz a densidade da Operação

- **WHEN** uma seção de leitura é aberta em qualquer largura de tela
- **THEN** nenhuma linha traz cabeçalho de coluna ou grade, nenhuma coluna aparece ou
  desaparece com a largura, e a página individual segue sendo onde a carta domina

### Requirement: A carta domina a página individual, com uma decisão só

A **página individual** de Guerreiro(a), de Mestre, de Apoiador e de comunidade SHALL
apresentar a carta como o **elemento maior da tela**, e SHALL pedir **uma decisão só**. O
que a página ainda comunica SHALL ficar **abaixo e menor** que a carta, sem disputar o
primeiro plano com ela.

Voltar NEVER SHALL contar como decisão: é saída, e mora na ação do cabeçalho.
(documento 15 §6, `RF-03-03`, `RF-03-05`, `RF-03-15`)

#### Scenario: A carta é o elemento maior da página de Guerreiro(a)

- **WHEN** a página individual de um Guerreiro(a) com autorização vigente é aberta
- **THEN** a carta domina a tela, e o portfólio e o desempenho ficam abaixo dela

#### Scenario: A página individual pede uma decisão só

- **WHEN** uma das quatro páginas individuais é aberta
- **THEN** ela apresenta uma única decisão, e sair não é contado como decisão

### Requirement: O ícone acompanha ação e estado, e nunca aparece sozinho

A App 06 SHALL usar o sistema de ícone da camada comum onde a tela tem ação ou estado, e
o ícone NEVER SHALL aparecer sem o rótulo textual que ele acompanha.

Nenhum estado SHALL passar a se comunicar apenas pelo ícone: a cor, a forma e o glifo
acompanham numeral ou rótulo, nunca o substituem. (documento 15 §§5, 11.1, princípio 3)

#### Scenario: Ação com ícone mantém o rótulo

- **WHEN** uma ação da vitrine é apresentada com ícone
- **THEN** o rótulo textual dela continua visível ao lado do glifo

#### Scenario: Nenhum estado depende do ícone

- **WHEN** uma tela apresenta estado com glifo
- **THEN** o mesmo estado continua legível em texto, numeral ou forma

### Requirement: A vitrine se identifica por chave de aplicação e o visitante segue anônimo

Toda chamada da App 06 ao núcleo SHALL levar a **chave da própria aplicação**, e NEVER SHALL
levar credencial de persona: a vitrine não tem persona autenticada. (`RN-03-33`)

#### Scenario: A aplicação se identifica com a própria chave

- **WHEN** a App 06 chama uma rota de dados do núcleo
- **THEN** a chamada leva a chave da App 06, e não a de outra aplicação

#### Scenario: Nenhuma chamada carrega credencial de persona

- **WHEN** a App 06 chama qualquer rota do núcleo
- **THEN** a chamada não leva credencial de persona alguma

### Requirement: A configuração de acesso ao núcleo alcança as seções no navegador

A configuração que a App 06 declara — chave de aplicação e endereço do núcleo — SHALL
alcançar o código executado **no navegador**, e não apenas o da publicação do site. Toda
seção que lê dado na visita SHALL conseguir chamar o núcleo. (`RF-03-02`, `RF-03-15`,
`RN-03-33`)

#### Scenario: Uma seção de leitura alcança o núcleo na visita

- **WHEN** uma seção que lê dado é apresentada ao visitante
- **THEN** a chamada ao núcleo sai levando a chave da App 06, e a seção apresenta o que
  foi lido

#### Scenario: A leitura que falha falha pelo núcleo, e não pela configuração

- **WHEN** uma seção que lê dado é apresentada e o núcleo não responde
- **THEN** a seção declara que não conseguiu carregar por causa da resposta do núcleo, e
  nunca porque a configuração de acesso não a alcançou

#### Scenario: O conteúdo da publicação não supre a leitura da visita

- **WHEN** a abertura é apresentada com o institucional que veio da publicação
- **THEN** as seções que leem na visita também apresentam o que leram, e a tela não fica
  com o institucional de pé e todas as demais seções em erro

### Requirement: A vitrine não guarda nada do visitante, no servidor ou no aparelho

A App 06 NEVER SHALL instalar cookie de rastreio, rastreador ou perfilamento do visitante, para
finalidade nenhuma, e NEVER SHALL guardar no aparelho preferência, escolha ou histórico de quem
visita. NEVER SHALL guardar **favorito** ou pessoa acompanhada, em lugar nenhum — nem no
servidor, nem no aparelho, nem em parâmetro de rota —, porque favoritar é função de **Apoiador
cadastrado na App 08**, e lá é leitura: não abre canal de contato. Havendo medição de audiência,
ela SHALL ser agregada e sem identificador de visitante. (`RF-03-38`, `RF-03-51`, `RN-03-15`,
`RN-03-16`, `RN-03-22`, PRD-03 §10)

#### Scenario: Nada é gravado no aparelho depois de uma visita inteira

- **WHEN** o visitante navega pela vitrine, troca de recorte e abre a pergunta do "Entrar"
- **THEN** nada da visita fica guardado no aparelho

#### Scenario: Nenhum rastreador de terceiro é carregado

- **WHEN** a vitrine carrega
- **THEN** nenhum cookie de rastreio, rastreador ou perfilamento é instalado

#### Scenario: Pedir para acompanhar não cria favorito

- **WHEN** o visitante, querendo acompanhar alguém, abre a página individual dessa pessoa,
  aciona "Quero apoiar" e depois recarrega a vitrine
- **THEN** nenhum favorito e nenhuma pessoa acompanhada existem em lugar nenhum, e a vitrine
  está idêntica à primeira visita

### Requirement: A vitrine não veicula publicidade nem patrocínio

A App 06 NEVER SHALL exibir publicidade ou patrocínio, e NEVER SHALL reservar espaço de tela
para eles. (`RF-03-50`, `RN-03-21`)

#### Scenario: Nenhuma tela traz anúncio

- **WHEN** o visitante percorre a vitrine
- **THEN** nenhuma tela exibe publicidade ou patrocínio, nem espaço reservado a eles

### Requirement: A vitrine oferece os três recortes de leitura, com sociedade civil como padrão

A App 06 SHALL oferecer os **três recortes de leitura** — sociedade civil, pesquisadores e
gestores públicos — e SHALL abrir no recorte **sociedade civil** sem que o visitante escolha
nada. (`RF-03-25`)

#### Scenario: A vitrine abre no recorte padrão

- **WHEN** o visitante abre a vitrine sem escolher recorte
- **THEN** ele está no recorte sociedade civil

#### Scenario: Os outros dois recortes estão alcançáveis

- **WHEN** o visitante procura outro recorte
- **THEN** pesquisadores e gestores públicos estão oferecidos na navegação

### Requirement: Trocar de recorte é navegação, e não cria área restrita nem coleta dado

A troca de recorte SHALL mudar a porta de entrada e a ordem do que é apresentado, e NEVER SHALL
mudar o conteúdo público disponível nem o direito de acesso. NEVER SHALL criar área restrita,
pedir cadastro, coletar dado do visitante ou guardar o recorte escolhido. (`RF-03-26`,
`RF-03-51`, `RN-03-22`)

#### Scenario: O recorte não muda o direito de acesso

- **WHEN** o visitante troca do recorte sociedade civil para pesquisadores
- **THEN** ele segue na mesma vitrine pública, sem cadastro e sem nada bloqueado

#### Scenario: O recorte escolhido não sobrevive à visita

- **WHEN** o visitante troca de recorte e volta à vitrine depois
- **THEN** a vitrine abre outra vez no recorte sociedade civil

### Requirement: Cada persona é encaminhada à sua aplicação, e a vitrine nunca autentica

Escolhida a persona, a App 06 SHALL encaminhar o visitante ao endereço da aplicação dela —
Guerreiro(a) à App 05, responsável à App 07, Mestre à App 09, Apoiador à App 08, gestão à App 03
e o aparelho da aula à App 01. A vitrine NEVER SHALL conferir nick, imagem, login social, senha
ou qualquer credencial: quem autentica é a aplicação de destino. (`RF-03-59`, `RN-03-27`)

#### Scenario: A persona escolhida chega à aplicação dela

- **WHEN** o visitante declara que é Mestre
- **THEN** ele é encaminhado ao endereço da App 09

#### Scenario: Nenhum campo de credencial existe na vitrine

- **WHEN** o visitante percorre a pergunta do "Entrar" inteira
- **THEN** nenhuma tela pede nick, imagem, senha ou login

### Requirement: A escolha de persona não é guardada

A App 06 NEVER SHALL guardar a persona escolhida, no servidor ou no aparelho: quem volta SHALL
encontrar a mesma pergunta. (`RF-03-60`, `RN-03-22`)

#### Scenario: A pergunta se repete na visita seguinte

- **WHEN** o visitante já escolheu uma persona antes e abre a vitrine outra vez
- **THEN** o "Entrar" pergunta novamente qual persona está entrando, sem escolha pré-marcada

### Requirement: Nenhuma tela de entrada revela nick, conta ou existência de cadastro

As telas do "Entrar" NEVER SHALL apresentar lista de nicks, sugestão, completação ou qualquer
confirmação de que uma conta existe ou não existe na plataforma. (`RF-03-61`)

#### Scenario: A entrada não lista quem existe

- **WHEN** o visitante escolhe a persona Guerreiro(a)
- **THEN** nenhum nick, conta ou cadastro é apresentado ou confirmado

### Requirement: Quem não tem cadastro recebe a orientação da sua persona, sem promessa de acesso

Para cada persona, a App 06 SHALL oferecer a orientação de quem **ainda não tem cadastro**, e
NEVER SHALL prometer acesso: entrar não cria cadastro. A orientação SHALL ser a da própria
persona — **pré-cadastro da App 08** para quem quer ser Apoiador, **formulário de participação da
vitrine**, com link para ele, para quem quer ser Mestre, e **procurar a gestão no encontro** para
responsável e Guerreiro(a). NEVER SHALL apresentar link que não resolve. (`RF-03-62`,
PRD-03 §5.9)

#### Scenario: Quem quer ser Apoiador é levado ao pré-cadastro

- **WHEN** o visitante declara que é Apoiador e diz que não tem cadastro
- **THEN** a orientação o leva ao pré-cadastro da App 08

#### Scenario: Responsável e Guerreiro(a) são orientados a procurar a gestão

- **WHEN** o visitante declara que é responsável, ou Guerreiro(a), e diz que não tem cadastro
- **THEN** a orientação é procurar a gestão no encontro, sem promessa de acesso

#### Scenario: A orientação do Mestre não oferece link quebrado

- **WHEN** o visitante declara que quer ser Mestre e diz que não tem cadastro
- **THEN** a orientação nomeia o formulário de participação e traz o link, que resolve para o
  formulário existente

### Requirement: A seção de leitura apresenta um registro por linha

A App 06 SHALL apresentar cada seção de leitura como **lista de registros**: uma linha por
registro, com o **avatar** quando o registro tem um e os **dados principais** da carta daquele
papel. A linha NEVER SHALL trazer cabeçalho de coluna, grade de tabela ou coluna que apareça
só a partir de uma largura. (`RF-03-02`, documento 11 §8.2)

#### Scenario: Cada registro ocupa uma linha

- **WHEN** uma seção de leitura é aberta e o núcleo devolve três registros
- **THEN** três linhas aparecem, cada uma com o avatar, quando o registro tem um, e os dados
  principais da carta daquele papel

#### Scenario: A lista não é tabela

- **WHEN** qualquer seção de leitura é aberta, em qualquer largura de tela
- **THEN** nenhuma linha traz cabeçalho de coluna ou grade, e nenhuma coluna aparece ou
  desaparece com a largura

#### Scenario: Registro sem avatar não abre buraco

- **WHEN** a seção de comunidades é aberta, e a Comunidade Virtual não tem avatar
- **THEN** a linha sai sem avatar, com nome, localização e vitalidade, e nenhum espaço vazio
  anuncia a ausência

### Requirement: A lista de leitura pagina em 10 registros, com avançar e voltar

Cada seção de leitura SHALL apresentar **10 registros por página**, com controle de **avançar**
e de **voltar** e a **posição declarada em texto**. Avançar e voltar SHALL percorrer a lista
inteira sem pular nem repetir registro, e NEVER SHALL guardar nada no aparelho do visitante.
(`RF-03-82`, `RN-03-22`)

#### Scenario: A primeira página traz dez registros

- **WHEN** uma seção de leitura é aberta e o núcleo tem mais de dez registros
- **THEN** dez linhas aparecem, com a posição em texto e o controle de avançar

#### Scenario: Avançar e voltar percorrem a lista inteira

- **WHEN** o visitante avança até a última página e volta até a primeira
- **THEN** cada registro apareceu uma vez, nenhum foi pulado e nenhum se repetiu

#### Scenario: A lista curta não oferece paginação

- **WHEN** uma seção de leitura é aberta e o núcleo devolve menos de dez registros
- **THEN** nenhum controle de avançar ou voltar é apresentado

#### Scenario: Percorrer a lista não guarda nada

- **WHEN** o visitante percorre várias páginas e fecha a aba
- **THEN** nada da navegação dele ficou gravado no aparelho ou no servidor

### Requirement: Cada seção de leitura declara a sua ordem

Cada seção de leitura SHALL apresentar os registros na ordem que o `RF-03-83` fixa: o
**ranking** por posição, o **portfólio** por data de validação **decrescente**, e **Mestres**,
**Apoiadores** e **Comunidades Virtuais** em ordem **alfabética** pela identificação que a
linha exibe. (`RF-03-83`)

#### Scenario: O portfólio abre pela criação mais recente

- **WHEN** o visitante abre o portfólio
- **THEN** a primeira linha é a criação validada mais recentemente

#### Scenario: Mestres, Apoiadores e comunidades saem em ordem alfabética

- **WHEN** qualquer das três seções é aberta
- **THEN** as linhas saem em ordem alfabética pela identificação que cada uma exibe

### Requirement: A vitrine não lista Guerreiros e Guerreiras

A App 06 SHALL apresentar a seção **Guerreiros e Guerreiras** com a **consulta por nick exato**
e nada mais, e NEVER SHALL listar, paginar ou rotacionar Guerreiros e Guerreiras em seção
alguma. A seção SHALL dizer, em uma frase, que a vitrine não lista quem está cadastrado.

A App 06 NEVER SHALL consumir a listagem pública de Guerreiros e Guerreiras, que **permanece
servida pelo núcleo** para quem constrói sobre a API. (`RF-03-12`, `RF-03-13`, `RN-03-06`)

#### Scenario: A seção traz a consulta e nenhuma lista

- **WHEN** o visitante abre a seção de Guerreiros e Guerreiras
- **THEN** ele encontra o campo de nick exato e a frase de que a vitrine não lista quem está
  cadastrado, e nenhum Guerreiro(a) é apresentado

#### Scenario: Nenhuma tela pública rotaciona conteúdo

- **WHEN** o visitante permanece em qualquer tela pública da vitrine
- **THEN** nada troca sozinho, e nada que ele precise ler depende de animação

#### Scenario: A listagem segue pública para terceiros

- **WHEN** uma aplicação de terceiro com chave válida pede a listagem pública de Guerreiros e
  Guerreiras
- **THEN** o núcleo responde, mesmo que a vitrine não a consuma

### Requirement: Cada linha abre a página individual, em endereço próprio

Cada linha SHALL abrir a **página individual** do personagem, em **endereço próprio**,
compartilhável e alcançável diretamente. A página de Guerreiro(a) SHALL ser alcançada pela
**consulta por nick exato**, pela **linha do ranking** e pelo **nick do autor no portfólio** —
nunca por linha de uma listagem de Guerreiros, que não existe. (`RF-03-03`, PRD-03 §5.1)

#### Scenario: A linha leva à página

- **WHEN** o visitante aciona uma linha de Mestre, de Apoiador ou de comunidade
- **THEN** a página individual daquele personagem abre, em endereço próprio

#### Scenario: A linha do ranking abre a página do Guerreiro(a)

- **WHEN** o visitante aciona uma linha do ranking
- **THEN** a página individual daquele Guerreiro(a) abre, em endereço próprio

#### Scenario: No portfólio, é o nick do autor que abre a página

- **WHEN** o visitante abre o portfólio e aciona o nick de um autor creditado
- **THEN** a página individual daquele Guerreiro(a) abre, e acionar o resto da linha não abre
  página alguma, porque a criação original não tem página individual

#### Scenario: O endereço direto resolve

- **WHEN** alguém abre diretamente o endereço da página de um Guerreiro(a) com autorização
  vigente
- **THEN** a página abre com a composição do documento 11 §8.2

### Requirement: Card e página exibem só avatar, nick, badges, poderes e desempenho

O card e a página do Guerreiro(a) SHALL exibir **avatar, nick, badges, poderes com níveis e
desempenho**, mais as criações originais que a variante do documento 11 §8.2 pede. NEVER SHALL
exibir imagem real, nome civil, rede social, canal de contato ou qualquer outro dado da criança,
em tela nenhuma da vitrine. A vitrine NEVER SHALL oferecer canal de contato com o Guerreiro(a)
ou com a família dele. A **linha do ranking** e a do **portfólio** NEVER SHALL ir além de
avatar, nick e o que o requisito daquela seção já exige. (`RF-03-05`, `RF-03-06`, `RN-03-04`,
`RN-03-05`, invariantes 10 e 12 do documento 99 §6)

Faltando à leitura o que a variante exige, a carta NEVER SHALL ser apresentada pela metade: a
tela SHALL dizer em uma frase o que tem, como o documento 11 §8.2 determina.

#### Scenario: O card mostra só o que é permitido

- **WHEN** o visitante vê o card de um Guerreiro(a), na página individual dele
- **THEN** ele vê avatar, nick, badges, poderes e desempenho, e nenhuma imagem real, nome civil,
  rede social ou contato

#### Scenario: A linha não mostra mais que o card

- **WHEN** o visitante vê uma linha do ranking ou do portfólio
- **THEN** ela não traz nada de criança além de avatar e nick, mais o que o requisito daquela
  seção exige

#### Scenario: A página não abre canal de contato

- **WHEN** o visitante percorre a página individual inteira
- **THEN** nenhuma tela oferece falar com o Guerreiro(a) ou com a família dele

#### Scenario: Carta incompleta não se apresenta

- **WHEN** a leitura não devolve o que a variante Guerreiro(a) exige
- **THEN** a carta não é apresentada, e a tela diz em uma frase o que tem

### Requirement: A busca é por nick exato, sem lista, sugestão ou completação

A App 06 SHALL oferecer busca por **nick exato**, e NEVER SHALL oferecer sugestão, completação,
lista de nicks ou contagem de resultados parecidos. Havendo autorização vigente, a busca SHALL
levar à página pública daquele Guerreiro(a). (`RF-03-11`, `RF-03-12`, `RN-03-06`, PRD-03 §5.6)

#### Scenario: Nick exato leva à página

- **WHEN** o visitante digita o nick exato de um Guerreiro(a) com autorização vigente
- **THEN** a página pública dele abre

#### Scenario: A busca não sugere nem completa

- **WHEN** o visitante digita parte de um nick
- **THEN** nenhuma sugestão, completação ou lista de nicks é apresentada

### Requirement: Nick inexistente e nick sem autorização recebem a mesma resposta

A App 06 SHALL apresentar **a mesma resposta** de "não encontrado" para nick inexistente e para
nick sem autorização de divulgação vigente, sem revelar qual dos dois casos ocorreu — na busca e
no endereço direto da página. (`RF-03-11`, `RN-03-07`, PRD-03 §§5.6, 5.7)

#### Scenario: Os dois casos respondem igual

- **WHEN** o visitante busca um nick que não existe, e depois um nick sem autorização vigente
- **THEN** as duas respostas são idênticas, e nenhuma diz qual caso ocorreu

#### Scenario: O endereço direto também não distingue

- **WHEN** alguém abre o endereço da página de um nick sem autorização vigente
- **THEN** a tela responde "não encontrado", como responderia a um nick inexistente

### Requirement: Quem não tem autorização vigente não aparece, e a revogação o retira na leitura seguinte

A App 06 NEVER SHALL exibir em card, página, portfólio ou ranking um Guerreiro(a) sem
autorização de divulgação vigente. Revogada a autorização, ele SHALL desaparecer das quatro
superfícies **na leitura seguinte**, e o endereço direto da página dele SHALL responder "não
encontrado". A vitrine NEVER SHALL guardar em cache no aparelho o que leu de um Guerreiro(a), de
modo que a revogação não sobreviva à leitura seguinte.

Pela mesma razão, o que a vitrine mostra de um Guerreiro(a) NEVER SHALL ser posto no
documento servido na publicação do site: conteúdo publicado dessa forma sobreviveria à
revogação até a publicação seguinte, e não há leitura seguinte que o retire. (`RF-03-13`,
`RF-03-14`, `RN-03-02`, `RN-03-03`, `RN-03-22`, PRD-03 §§5.7, 10)

#### Scenario: Sem autorização, não aparece em lugar nenhum

- **WHEN** um Guerreiro(a) não tem autorização vigente
- **THEN** ele não está em card, página, portfólio nem ranking, nem por endereço direto

#### Scenario: A revogação vale na leitura seguinte

- **WHEN** o responsável revoga a autorização e o visitante recarrega a vitrine
- **THEN** o Guerreiro(a) já não aparece em nenhuma das quatro superfícies

#### Scenario: A revogação não espera a publicação seguinte do site

- **WHEN** o responsável revoga a autorização e o visitante recarrega a vitrine sem que o
  site tenha sido publicado de novo
- **THEN** o Guerreiro(a) já não aparece em nenhuma das quatro superfícies

#### Scenario: A criação em equipe permanece com os demais autores

- **WHEN** um dos creditados de uma criação em equipe tem a autorização revogada
- **THEN** a vitrine apresenta o que o núcleo devolver, sem citar o revogado

### Requirement: A repetição da busca encontra espera crescente explicada, sem CAPTCHA nem cadastro

Freada a origem pela repetição da busca por nick, a App 06 SHALL explicar em **linguagem
simples** o motivo e **quanto tempo falta esperar**, com o tempo que o núcleo devolveu. NEVER
SHALL pedir CAPTCHA, cadastro ou login para seguir, e NEVER SHALL guardar no aparelho qualquer
marca de quem foi freado. (`RF-03-36`, `RF-03-37`, `RN-03-08`, `RN-03-34`, PRD-03 §§5.6, 12)

#### Scenario: A espera é explicada

- **WHEN** o visitante repete a busca por nick até ser freado
- **THEN** a tela diz por que houve a espera e quanto tempo falta, em linguagem simples

#### Scenario: A espera não pede nada do visitante

- **WHEN** o visitante está esperando o freio passar
- **THEN** nenhuma tela pede CAPTCHA, cadastro ou login

### Requirement: O portfólio público exibe as criações autorizadas com trilha, data e autoria

A App 06 SHALL exibir o **portfólio** do acervo autorizado, cada item em **uma linha**, com o
**título** em destaque, a **data** em que o Mestre o aprovou e a **autoria por nick** de cada
creditado, com o **avatar** de cada um. A linha SHALL trazer também a **trilha**, exceto quando
o título já é o nome dela — a criação da culminância —, caso em que NEVER SHALL repeti-lo
(decisão do fundador, 2026-11-04). Cada **nick creditado** SHALL abrir a página individual
daquele Guerreiro(a). NEVER SHALL exibir item cujo creditado não tenha autorização vigente, nem
item sem aprovação do Mestre. O acervo tem **três** fontes — a comprovação aprovada do prático,
a criação da culminância e o registro aprovado da customização do kit —, e a do registro de
customização SHALL sair com a **descrição** do Guerreiro(a) como título e a **trilha** em que o
kit foi recebido. A seção SHALL sair em ordem **decrescente** por data de aprovação e SHALL
manter o nome "Portfólio de criações originais". (`RF-03-08`, `RF-03-83`, `RF-03-84`,
`RF-03-88`, `RN-03-02`, `RN-03-41`, `RN-03-43`)

Isto **substitui** a saída **sem título**, decidida em 2026-09-28, quando título nenhum
existia.

#### Scenario: A criação aparece com trilha, data e autoria

- **WHEN** o visitante abre o portfólio
- **THEN** cada linha traz o título em destaque, a data de aprovação, a trilha quando ela não
  é o título, e o avatar e o nick de cada autor creditado

#### Scenario: A comprovação aprovada traz o título curto e a trilha

- **WHEN** o visitante abre o portfólio e vê a linha de uma comprovação de desafio prático
  aprovada
- **THEN** a linha traz o título curto declarado pelo Mestre e, ao lado da data, a trilha da
  missão

#### Scenario: A customização aprovada traz a descrição e a trilha do kit

- **WHEN** o visitante abre o portfólio e vê a linha de um registro de customização do kit
  aprovado
- **THEN** a linha traz a descrição do Guerreiro(a) como título e, ao lado da data, a trilha em
  que o kit foi recebido

#### Scenario: A criação da culminância não repete a trilha

- **WHEN** o visitante abre o portfólio e vê a linha de uma criação da culminância, cujo título
  é o nome da trilha
- **THEN** o nome da trilha aparece uma vez, como título, e não uma segunda vez na linha

#### Scenario: O portfólio não exibe quem não autorizou

- **WHEN** uma criação tem creditado sem autorização vigente
- **THEN** ela não aparece no portfólio

#### Scenario: A criação mais recente abre o portfólio

- **WHEN** o visitante abre o portfólio
- **THEN** a primeira linha é o item aprovado mais recentemente, de qualquer uma das
  três fontes

#### Scenario: O nick creditado abre a página do autor

- **WHEN** o visitante aciona o nick de um autor creditado
- **THEN** a página individual daquele Guerreiro(a) abre, em endereço próprio

### Requirement: O ranking público exibe só pontos regulares e só quem autorizou

A App 06 SHALL exibir o ranking público com **apenas pontos regulares** e **apenas** Guerreiros
e Guerreiras com autorização de divulgação vigente. NEVER SHALL exibir ponto extra, saldo de
moedas ou valor em reais no ranking. Cada posição SHALL sair em **uma linha**, com **avatar**,
nick, posição e pontos regulares, e a linha SHALL abrir a **página individual** daquele
Guerreiro(a). (`RF-03-09`, `RF-03-03`, `RN-03-02`, invariante 16 do documento 99 §6)

#### Scenario: O ranking é de ponto regular

- **WHEN** o visitante abre o ranking
- **THEN** a pontuação exibida é a de pontos regulares, e nenhuma outra

#### Scenario: Quem não autorizou não está no ranking

- **WHEN** um Guerreiro(a) sem autorização vigente teria posição no ranking
- **THEN** ele não aparece, e a numeração exibida não deixa buraco

#### Scenario: A linha do ranking traz o avatar e abre a página

- **WHEN** o visitante abre o ranking e aciona uma linha
- **THEN** a linha trazia avatar, nick, posição e pontos regulares, e a página individual
  daquele Guerreiro(a) abre

### Requirement: A seção de comunidades apresenta cada Comunidade Virtual em linha e em página

A App 06 SHALL apresentar a seção **Comunidades Virtuais** com uma linha por comunidade, **sem
avatar**, e cada linha SHALL abrir a **página da comunidade** em endereço próprio, alcançável
direto e compartilhável. A **representação visual** do documento 11 §8.3 é da página, nunca da
linha.

A seção SHALL aparecer nos três recortes de leitura em que o PRD-03 §5 a descreve, sem mudar o
conteúdo de um recorte para outro. (`RF-03-02`, `RF-03-15`, documento 11 §§8.2, 8.3, PRD-03
§§5.1, 5.2, 5.3)

#### Scenario: Cada comunidade sai em linha

- **WHEN** a seção de comunidades é aberta e o núcleo devolve três comunidades
- **THEN** três linhas aparecem, cada uma com nome, localização e o número de vinculados, e
  nenhuma com avatar

#### Scenario: A linha abre a página da comunidade em endereço próprio

- **WHEN** o visitante aciona a linha de uma comunidade
- **THEN** a página daquela comunidade abre em endereço próprio, com a representação visual, e
  o mesmo endereço, aberto direto, leva à mesma página

#### Scenario: Comunidade sem os indicadores continua em linha

- **WHEN** o núcleo devolve uma comunidade com os quatro indicadores nulos
- **THEN** a linha dela aparece com o que a leitura devolveu, e a ausência de indicador não a
  retira da lista

### Requirement: O painel da comunidade exibe as séries do território agregadas até o bairro

A página da comunidade SHALL exibir as **séries históricas do território**, agregadas até o
**bairro**, com a evolução no tempo. Nenhuma tela da vitrine SHALL exibir nick, nome, avatar ou
código de coletor, e nenhuma SHALL oferecer recorte, filtro ou ordenação por coletor.

O painel NEVER SHALL pedir nem apresentar granularidade abaixo do bairro; quem precisa do
conjunto completo SHALL ser encaminhado ao formulário de solicitação de dados. (`RF-03-15`,
`RF-03-16`, `RN-03-09`, `RN-03-10`, invariantes 7 e 12 do documento 99 §6, PRD-03 §5.2)

#### Scenario: A série aparece por tipo de coleta e bairro

- **WHEN** a página de uma comunidade com registros de dois tipos de coleta em dois bairros é
  aberta
- **THEN** o painel apresenta os recortes por tipo e bairro, com a evolução no tempo de cada um

#### Scenario: Nenhuma tela do painel identifica quem coletou

- **WHEN** o visitante percorre o painel inteiro de uma comunidade
- **THEN** nenhum nick, nome, avatar ou código de coletor aparece, e não há como recortar a
  série por uma pessoa

#### Scenario: O painel não oferece granularidade abaixo do bairro

- **WHEN** o visitante procura no painel um recorte de rua, condomínio, bloco ou quadra
- **THEN** nenhum existe, e a tela diz que a granularidade fina sai pela solicitação do
  conjunto de dados

### Requirement: Cada recorte do painel declara a metodologia e os registros válidos

O painel SHALL declarar, para cada recorte publicado, **o que se mede** com a unidade, a
**cadência**, o **período coberto**, a **origem da medição** — registro manual, por voz ou por
sensor construído na trilha — e o **número de registros válidos** do período apresentado.

A declaração SHALL acompanhar o recorte na própria tela, em linguagem legível por quem não
conhece a plataforma, e NEVER SHALL exigir que o visitante abra outra página para saber o que
está olhando. (`RF-03-17`, `RF-03-18`, PRD-03 §5.2)

#### Scenario: O recorte apresenta a metodologia junto do gráfico

- **WHEN** o visitante abre um recorte do painel
- **THEN** ele lê ali o que se mede com a unidade, a cadência, o período coberto, a origem da
  medição e quantos registros válidos sustentam aquele recorte

#### Scenario: A metodologia acompanha o período apresentado

- **WHEN** o painel apresenta um período mais estreito que a série inteira
- **THEN** o período coberto e a contagem de registros válidos exibidos são os daquele período

### Requirement: O recorte inativo aparece sinalizado, sem sumir do painel

O painel SHALL apresentar o recorte cuja coleta parou **sinalizado como inativo**, mantendo os
pontos já registrados e a metodologia dele — o dado é permanente, e o que muda é o sinal. O
recorte inativo NEVER SHALL ser removido, ocultado por padrão ou apresentado como ausência de
dado. (`RF-03-19`, documento 11 §8.3, invariante 7 do documento 99 §6)

#### Scenario: A série interrompida continua no painel, marcada

- **WHEN** um recorte da comunidade está inativo
- **THEN** ele aparece no painel com os seus pontos, marcado como inativo

#### Scenario: A marca de inativo é legível sem depender de cor

- **WHEN** o recorte inativo é apresentado
- **THEN** a condição de inativo se lê em texto, não só por cor

### Requirement: A comunidade sem dado aparece vazia, e o desenho cresce com o dado

A App 06 SHALL apresentar a comunidade recém-criada como **território vazio**, com nome e
contorno, em vez de omiti-la ou de apresentar erro, e SHALL fazer a representação visual
**crescer** conforme os registros acumulam, pela representação da camada comum.

Nenhum elemento do desenho SHALL aparecer sem fato que o sustente. (`RF-03-20`, `RF-03-21`,
documento 11 §8.3, documento 15 §5)

#### Scenario: Comunidade sem registro aparece vazia, não ausente

- **WHEN** uma comunidade criada por Admin ainda não tem registro algum
- **THEN** ela aparece na seção com nome e contorno, como território vazio

#### Scenario: O território ganha corpo conforme o dado chega

- **WHEN** a mesma comunidade passa a ter séries e registros válidos
- **THEN** a representação dela cresce e ganha detalhe na medida desse acúmulo

### Requirement: A cobertura da Agenda 2030 é da comunidade e do ciclo, nunca de um Guerreiro(a)

A App 06 SHALL apresentar o painel de **cobertura da Agenda 2030** agregado por **comunidade** e
por **ciclo**, com o rótulo do ciclo a que os números se referem. A cobertura NEVER SHALL
aparecer vinculada a um Guerreiro(a), nem por nick, avatar ou qualquer recorte que isole
alguém: a etiqueta é descritiva e agregada.

O painel SHALL destacar a contribuição do projeto à **meta 17.18** — dado local desagregado do
território — e SHALL registrar o **ODS 18** como **adoção voluntária do Brasil**, nunca como
objetivo oficial da ONU. (`RF-03-22`, `RF-03-23`, `RF-03-24`, `RN-03-19`, `RN-03-20`, PRD-03
§5.3)

#### Scenario: A cobertura sai por comunidade e por ciclo

- **WHEN** o painel de cobertura é aberto
- **THEN** ele apresenta, por comunidade, os objetivos que as trilhas e os desafios daquela
  comunidade tocaram, com o rótulo do ciclo

#### Scenario: Nenhuma etiqueta aparece por Guerreiro(a)

- **WHEN** o visitante percorre o painel de cobertura inteiro
- **THEN** nenhuma etiqueta ODS aparece ligada a uma pessoa

#### Scenario: A meta 17.18 e o ODS 18 saem com a redação correta

- **WHEN** o painel de cobertura é apresentado
- **THEN** a meta 17.18 aparece como a contribuição própria do projeto, e o ODS 18 aparece
  declarado como adoção voluntária do Brasil, não como objetivo da ONU

### Requirement: O recorte de gestores públicos abre com o bloco sobre a utilidade ao município

O recorte **gestores públicos** SHALL abrir com um **bloco em destaque**, **antes** do painel,
que traduza a plataforma para quem decide: que dado ela produz e para que serve, com **usos
concretos** do dado, o **caminho para pedir o conjunto completo**, como apoiar e como replicar o
modelo, já que o código é aberto.

O mesmo bloco SHALL declarar os limites: o dado é **agregado e anonimizado, nunca por
Guerreiro(a)**, e **não substitui indicador oficial** — é evidência produzida por moradores
sobre o próprio lugar. (`RF-03-63`, `RF-03-64`, `RF-03-65`, `RN-03-28`, PRD-03 §5.3)

#### Scenario: O bloco abre o recorte, antes do painel

- **WHEN** o visitante entra pelo recorte de gestores públicos
- **THEN** o bloco em destaque é a primeira coisa da tela, e o painel do território vem abaixo
  dele

#### Scenario: O bloco nomeia usos concretos e o caminho do conjunto completo

- **WHEN** o bloco é apresentado
- **THEN** ele lista usos concretos do dado e diz por onde se pede o conjunto completo

#### Scenario: O bloco declara os dois limites

- **WHEN** o bloco é apresentado
- **THEN** ele diz que o dado é agregado e nunca sai por Guerreiro(a), e que não substitui
  indicador oficial

### Requirement: O formulário de participação pede o mínimo e declara o que a solicitação não faz

A App 06 SHALL oferecer o **formulário de solicitação de participação** em endereço próprio,
que exige **nome, e-mail, WhatsApp, pretensão (Mestre ou Apoiador) e apresentação**, e aceita
**instituição** e **links comprobatórios** como opcionais. **Antes do envio**, a tela SHALL
declarar que a solicitação **não cria cadastro nem acesso**, que quem avalia é um **Admin** e
que o prazo de resposta é de **7 dias**. A solicitação SHALL ser enviada ao núcleo, que a grava
na fila da App 03. (`RF-03-27`, `RF-03-28`, `RF-03-29`, `RF-03-30`, `RF-03-31`, `RN-03-11`,
`RN-03-12`, PRD-03 §5.4)

#### Scenario: Os avisos aparecem antes do envio

- **WHEN** o visitante abre o formulário de participação
- **THEN** a tela diz que a solicitação não cria cadastro nem acesso, que um Admin avalia e que
  o prazo é de 7 dias, antes de qualquer envio

#### Scenario: Campo obrigatório em falta aponta o campo

- **WHEN** o visitante envia sem um dos cinco campos obrigatórios
- **THEN** a tela aponta o campo em falta e nada é enviado

#### Scenario: Instituição e links são opcionais

- **WHEN** o visitante envia com os cinco campos obrigatórios e sem instituição nem links
- **THEN** o envio segue ao núcleo

### Requirement: O formulário de dados declara as condições da entrega

A App 06 SHALL oferecer o **formulário de solicitação de dados** em endereço próprio, que exige
**solicitante, instituição, e-mail e finalidade declarada**, e o **recorte pedido** que o núcleo
registra junto. A tela SHALL declarar, antes do envio, que a entrega é **gratuita, anonimizada,
licenciada em CC BY-SA, depende de aprovação de um Admin e é respondida em 7 dias**. (`RF-03-32`,
`RF-03-33`, `RN-03-12`, `RN-03-13`, `RN-03-14`, PRD-03 §5.2)

#### Scenario: As condições aparecem antes do envio

- **WHEN** o visitante abre o formulário de dados
- **THEN** a tela declara a entrega gratuita, anonimizada, em CC BY-SA, dependente de aprovação
  e respondida em 7 dias

#### Scenario: Campo obrigatório em falta aponta o campo

- **WHEN** o visitante envia sem solicitante, instituição, e-mail, finalidade ou recorte
- **THEN** a tela aponta o campo em falta e nada é enviado

### Requirement: O envio confirma o registro e nunca devolve dado, arquivo ou acesso

Registrada a solicitação, a App 06 SHALL confirmar na tela o **protocolo e o prazo** que o núcleo
devolveu e dizer que o retorno virá pelo **contato declarado**, sem e-mail automático da
plataforma. NEVER SHALL apresentar dado, arquivo, link de download, chave ou acesso no ato, em
nenhum dos dois formulários. (`RF-03-31`, `RF-03-34`, `RN-03-11`, `RN-03-13`, PRD-03 §§5.4, 5.2)

#### Scenario: Confirmação mostra protocolo e prazo

- **WHEN** o núcleo registra a solicitação
- **THEN** a tela mostra o protocolo e o prazo e diz que o retorno vem pelo contato declarado

#### Scenario: Solicitação de dados não entrega nada

- **WHEN** a solicitação de dados é registrada
- **THEN** a tela não oferece arquivo nem link de download e diz que a entrega depende de
  aprovação de um Admin

### Requirement: O envio repetido encontra espera crescente explicada, sem CAPTCHA nem cadastro

Freada a origem pelo envio repetido de qualquer dos dois formulários, a App 06 SHALL explicar
em **linguagem simples** o motivo e **quanto tempo falta**, com o tempo que o núcleo devolveu,
e SHALL manter o que o visitante já preencheu. NEVER SHALL pedir CAPTCHA, cadastro ou login, e
NEVER SHALL guardar no aparelho marca de quem foi freado nem o conteúdo digitado. (`RF-03-35`,
`RF-03-37`, `RN-03-08`, `RN-03-34`, PRD-03 §5.4)

#### Scenario: A espera é explicada nos dois formulários

- **WHEN** o núcleo recusa o envio com 429 e o tempo de espera
- **THEN** a tela diz por que houve a espera e quanto falta, em linguagem simples, e o que foi
  digitado continua no formulário

#### Scenario: A espera não pede nada e não deixa rastro

- **WHEN** o visitante espera o freio passar
- **THEN** nenhuma tela pede CAPTCHA, cadastro ou login, e nada é gravado no aparelho

### Requirement: "Quem somos" exibe o texto publicado, a nota de transparência sobre IA e o bloco "Licenças"

A App 06 SHALL exibir a seção **"Quem somos"** com o texto publicado, e a **nota de
transparência sobre IA** SHALL viver **dentro dela**, e não em seção própria, com **endereço
estável** a que o texto reescrito por IA nas demais aplicações possa apontar. O bloco
**"Licenças"** SHALL aparecer na mesma seção, e a nota SHALL remeter a ele quanto ao gerado com
auxílio de IA. Seção sem texto publicado SHALL dizer que o conteúdo **ainda não foi publicado**.
(`RF-03-45`, `RF-03-48`, PRD-03 §3.1)

#### Scenario: A nota aparece dentro de "Quem somos"

- **WHEN** o visitante abre "Quem somos" com a nota publicada
- **THEN** a nota e o bloco "Licenças" aparecem dentro da seção, cada um sob o seu título

#### Scenario: O endereço da nota leva direto a ela

- **WHEN** o visitante abre o endereço da nota de transparência
- **THEN** a vitrine mostra "Quem somos" com a nota em foco

#### Scenario: Seção sem texto não inventa conteúdo

- **WHEN** o núcleo devolve a seção sem texto
- **THEN** a tela diz que o conteúdo ainda não foi publicado, e nenhum texto de exemplo aparece

### Requirement: O vídeo de apresentação é um acesso, e nunca um player de terceiro embutido

Havendo link de vídeo em "Quem somos", a App 06 SHALL oferecer o **acesso ao vídeo de
apresentação** por link, e NEVER SHALL embutir player nem carregar recurso de terceiro ao abrir
a página, para não instalar cookie ou rastreador. Sem link, a seção SHALL sair sem espaço
vazio. (`RF-03-49`, `RF-03-51`, `RN-03-22`)

#### Scenario: Com link, a tela oferece o vídeo sem carregar terceiro

- **WHEN** "Quem somos" chega com o link do vídeo
- **THEN** a tela oferece o acesso ao vídeo, e nenhuma requisição a terceiro parte da vitrine
  antes de o visitante acionar o link

#### Scenario: Sem link, a seção não deixa espaço vazio

- **WHEN** "Quem somos" chega sem link de vídeo
- **THEN** nada aparece no lugar do vídeo

### Requirement: Toda tela traz o aviso de coleta, com acesso à área detalhada

A App 06 SHALL exibir, em **toda tela**, incluindo a página individual, a da comunidade e os
formulários, um aviso **discreto** de que a vitrine **não coleta dado de quem visita** e de que
só os formulários gravam o que a pessoa digita, com acesso à **área detalhada**. O aviso NEVER
SHALL bloquear a tela nem exigir confirmação, e NEVER SHALL guardar no aparelho que foi visto ou
acionado. (`RN-03-23`, `RF-03-51`, PRD-03 §11)

#### Scenario: O aviso está em toda tela

- **WHEN** o visitante abre um recorte, a página de um Guerreiro(a), a página de uma comunidade
  ou um formulário
- **THEN** cada uma traz o aviso, com o acesso à área detalhada

#### Scenario: O aviso não interrompe e não deixa rastro

- **WHEN** o visitante usa a tela sem acionar o aviso
- **THEN** nada é bloqueado ou pedido, e nada é gravado no aparelho

### Requirement: A área detalhada explica o que a plataforma coleta, de quem, para quê e por quanto tempo

A App 06 SHALL oferecer a **área detalhada** em endereço próprio, explicando em **linguagem
simples**, para cada dado, **o que a plataforma coleta, de quem, para quê e por quanto tempo**,
e SHALL declarar que a **vitrine não coleta dado do visitante**: sem login, sem cadastro, sem
cookie de rastreio e sem perfilamento. (`RF-03-52`, `RF-03-53`, `RN-03-22`, PRD-03 §11)

#### Scenario: A área detalhada traz a tabela de coleta em linguagem simples

- **WHEN** o visitante abre a área detalhada
- **THEN** ela lista cada dado com de quem é, para quê serve e por quanto tempo é guardado

#### Scenario: A área declara que a vitrine não coleta do visitante

- **WHEN** o visitante lê a área detalhada
- **THEN** ela declara que a vitrine não coleta dado de quem visita, não instala cookie de
  rastreio nem perfila

#### Scenario: Abrir a área não deixa rastro

- **WHEN** o visitante abre a área detalhada e recarrega a página
- **THEN** `localStorage`, `sessionStorage` e cookie seguem vazios

### Requirement: A chamada é do projeto e a porta não sabe quem estava sendo visto

A chamada SHALL ser **do projeto**, e NEVER SHALL oferecer apoiar, apadrinhar ou favorecer a
pessoa ou a comunidade exibida na página de origem. A porta NEVER SHALL receber nick, nome,
identificador ou qualquer marca de quem estava sendo visto — nem no endereço, nem em parâmetro,
nem em estado da aplicação —, e nenhuma tela dela SHALL citar essa pessoa. (`RF-03-41`,
`RN-03-25`, PRD-03 §5.5)

#### Scenario: A porta não cita a pessoa da página de origem

- **WHEN** o visitante aciona a chamada na página individual de um Guerreiro(a)
- **THEN** a porta abre sem citar o nick nem o nome de quem estava sendo visto, e o endereço da
  porta não os carrega

#### Scenario: A chamada não vincula o apoio a quem está na tela

- **WHEN** o visitante lê a chamada em uma página individual
- **THEN** ela convida a participar do projeto, e não a apoiar a pessoa ou a comunidade da
  página

### Requirement: A porta pergunta o que a pessoa traz e encaminha

A porta SHALL perguntar **o que a pessoa traz**, logo depois da doação sem cadastro, e SHALL
encaminhar conforme a resposta:
quem traz **dinheiro** ao **pré-cadastro da App 08**; quem traz **insumo, equipamento ou
alimento, serviço, conteúdo educacional, código, divulgação** ou a **pretensão de ensinar** ao
**formulário de solicitação de participação da vitrine**. A porta SHALL nomear, em cada
modalidade, o comprobatório que ela pede. O encaminhamento NEVER SHALL exigir campo que o
formulário não tem, e a escolha da modalidade NEVER SHALL ser guardada. (`RF-03-78`,
`RF-03-42`, documento 14 §§10, 11, documento 02 §1, decisões do fundador de 2026-09-29 e de
2026-11-12)

#### Scenario: Quem traz dinheiro vai ao pré-cadastro

- **WHEN** o visitante declara na porta que vai aportar em dinheiro
- **THEN** a porta o encaminha ao pré-cadastro da App 08, nomeando o comprovante da
  transferência

#### Scenario: Quem traz material, serviço, conteúdo, código, divulgação ou quer ensinar vai ao formulário

- **WHEN** o visitante declara na porta qualquer modalidade que não é dinheiro
- **THEN** a porta o encaminha ao formulário de solicitação de participação da vitrine, nomeando
  o comprobatório daquela modalidade

#### Scenario: A escolha da modalidade não sobrevive à recarga

- **WHEN** o visitante escolhe uma modalidade e recarrega a porta
- **THEN** a porta volta à pergunta, sem lembrar a escolha

### Requirement: A porta apresenta o que é ser Apoiador e declara que nada ali cria acesso

A porta SHALL apresentar o que é ser Apoiador — **aportar**, **propor desafios extras** e
**acompanhar favoritos** — e SHALL declarar, **antes de qualquer envio**, que nada ali cria
cadastro nem acesso: quem cadastra Apoiador é um **Admin**, que confere o comprovante, com prazo
de **7 dias**. A porta NEVER SHALL pedir credencial, senha ou documento do visitante.
(`RF-03-42`, `RN-03-17`, PRD-03 §5.5)

#### Scenario: A porta explica o papel antes de encaminhar

- **WHEN** o visitante abre a porta
- **THEN** a tela explica que o Apoiador aporta, propõe desafios extras e acompanha favoritos

#### Scenario: A porta declara que não cria cadastro nem acesso

- **WHEN** o visitante lê a porta
- **THEN** a tela diz que nada ali cria cadastro nem acesso, que um Admin avalia e que o prazo
  é de 7 dias

### Requirement: A porta oferece também doar pela chave PIX e ver as necessidades em aberto

A porta SHALL oferecer, a quem não quer se cadastrar agora, os dois caminhos que dispensam
cadastro: **doar pela chave PIX** da pessoa jurídica vinculada, a que o conteúdo institucional
guarda na seção "Como apoiar", e **ver as necessidades de recurso em aberto**. A doação SHALL
ser a **primeira seção** da porta, antes de "Quero apoiar" e do que é ser Apoiador, com título
do mesmo nível. A chave PIX SHALL vir do que o núcleo devolve, e nenhum valor SHALL ficar
escrito na aplicação. Sendo a porta o **único** lugar público onde a chave aparece, a porta
NEVER SHALL deixar de oferecê-la quando o núcleo a devolve. (`RF-03-43`, `RF-03-46`,
`RF-03-78`, PRD-03 §5.5, decisões do fundador de 2026-10-11 e de 2026-11-12)

#### Scenario: Quem não quer se cadastrar encontra o PIX

- **WHEN** o visitante abre a porta e o núcleo devolve a seção "Como apoiar" publicada
- **THEN** a porta mostra a chave PIX e o titular, sem pedir cadastro

#### Scenario: A porta abre pela doação

- **WHEN** o visitante abre a porta
- **THEN** o primeiro título da página é "Doar sem se cadastrar", seguido do título "Quero
  apoiar", ambos do mesmo nível

#### Scenario: A porta mostra o que falta hoje

- **WHEN** o visitante abre a porta e há necessidade de recurso em aberto
- **THEN** a porta lista as necessidades em aberto

#### Scenario: A chave publicada é a que o Admin editou

- **WHEN** o Admin republica "Como apoiar" com outra chave
- **THEN** a porta mostra a chave nova, sem depender de nova versão da aplicação

### Requirement: Recusar o convite devolve o visitante à navegação, sem gravar nada

A porta SHALL oferecer a saída de quem desiste, que SHALL devolver o visitante à navegação
pública. A recusa NEVER SHALL gravar nada sobre a visita, em lugar nenhum, e NEVER SHALL
insistir, repetir o convite nem impedir a saída. (`RF-03-44`, `RF-03-38`, `RN-03-15`,
PRD-03 §5.5)

#### Scenario: Quem desiste volta à navegação

- **WHEN** o visitante abre a porta e aciona a saída
- **THEN** ele volta à navegação pública, sem ter preenchido nada

#### Scenario: A recusa não deixa marca

- **WHEN** o visitante recusa o convite e depois recarrega a vitrine
- **THEN** nada da recusa foi gravado, e a vitrine está idêntica à primeira visita

### Requirement: A vitrine publica as necessidades de recurso em aberto, sem pessoa e sem reais

A App 06 SHALL publicar as **necessidades de recurso em aberto** com **tipo de recurso**,
**quantidade que falta**, **valor em moedas**, **comunidade**, **ponto de apoio**, **data e
horário da aula**. Necessidade cujo tipo está sem vigência de referência SHALL aparecer **sem
valor em moedas**, e NEVER SHALL aparecer com valor arbitrado pela aplicação. Nenhuma linha
SHALL exibir valor em reais, e nenhuma SHALL identificar Guerreiro(a), responsável ou provedor.
Não havendo necessidade em aberto, a tela SHALL dizer isso. (`RF-03-47`, `RF-03-10`, `RN-03-18`)

#### Scenario: A necessidade sai com o que o PRD pede

- **WHEN** a vitrine publica uma necessidade em aberto
- **THEN** a linha traz tipo de recurso, quantidade que falta, valor em moedas, comunidade,
  ponto de apoio e a data com o horário da aula

#### Scenario: Nenhuma linha traz reais nem pessoa

- **WHEN** o visitante lê as necessidades em aberto
- **THEN** nenhuma linha exibe valor em reais e nenhuma identifica Guerreiro(a), responsável ou
  provedor

#### Scenario: Tipo sem vigência aparece sem moedas

- **WHEN** a necessidade chega do núcleo sem valor em moedas
- **THEN** a linha aparece sem o valor, e a aplicação não arbitra nenhum

#### Scenario: Sem necessidade em aberto a tela diz isso

- **WHEN** não há necessidade de recurso em aberto
- **THEN** a tela diz que nenhuma necessidade está em aberto

### Requirement: A seção de Mestres apresenta cada Mestre em linha e em página

A App 06 SHALL apresentar a seção **Mestres** com uma linha por Mestre, e cada linha SHALL
abrir a **página individual do Mestre** em endereço próprio, alcançável direto e
compartilhável.

A página SHALL detalhar o que o documento 11 §8.2 atribui a ela: as **habilidades**, as
**trilhas de autoria**, a **prova pública** — currículo, portfólios, redes sociais e
documentos comprobatórios externos, cada um como link com rótulo — e **quantas vezes ele
sustentou atividade que estava sem recurso**, na variante Mestre da carta.

A App 06 NEVER SHALL oferecer edição da página: editar é ato do próprio Mestre, na App 09.
(`RF-03-02`, `RF-03-03`, `RF-03-07`, PRD-03 §4, documento 11 §8.2)

#### Scenario: Cada Mestre sai em linha

- **WHEN** a seção de Mestres é aberta e o núcleo devolve três Mestres
- **THEN** três linhas aparecem, cada uma com avatar, a identificação e as áreas de habilidade

#### Scenario: A linha abre a página do Mestre em endereço próprio

- **WHEN** o visitante aciona a linha de um Mestre
- **THEN** a página daquele Mestre abre em endereço próprio, com a carta dominando a tela, e o
  mesmo endereço, aberto direto, leva à mesma página

#### Scenario: A página traz a prova pública como link

- **WHEN** o visitante abre a página de um Mestre com currículo e portfólio declarados
- **THEN** os dois aparecem como link, cada um com o rótulo do que aponta

#### Scenario: A vitrine não edita a página do Mestre

- **WHEN** o visitante abre a página de um Mestre
- **THEN** nenhuma ação de editar, acrescentar ou remover é apresentada

### Requirement: A seção de Apoiadores apresenta cada Apoiador em linha e em página

A App 06 SHALL apresentar a seção **Apoiadores** com uma linha por Apoiador, levando o
**total em moedas**, e cada linha SHALL abrir a **página individual do Apoiador** em endereço
próprio, alcançável direto e compartilhável.

A página SHALL detalhar o que o documento 11 §8.2 atribui a ela: os **aportes em moedas**, o
**nível de sustento** e os **selos**, os **desafios extras propostos com a efetividade deles**
— trilha, período e quantos concluíram — e a **prova do apoio**, como link com rótulo.

A seção NEVER SHALL apresentar Apoiador sem aporte homologado, NEVER SHALL exibir valor em
reais, NEVER SHALL exibir posição e NEVER SHALL ordenar, classificar, comparar ou oferecer
ordenação de Apoiadores por valor aportado: a ordem é **alfabética** pela identificação que a
linha exibe, e é ela, com a ausência de posição, que impede o pódio. (`RF-03-02`, `RF-03-03`,
`RF-03-07`, `RF-03-10`, `RF-03-55`, `RF-03-56`, `RF-03-57`, `RF-03-66`, `RF-03-80`,
`RN-03-18`, `RN-03-26`, `RN-03-37`, `RN-03-40`, `RN-14-38`)

#### Scenario: Cada Apoiador com aporte homologado sai em linha

- **WHEN** a seção de Apoiadores é aberta e o núcleo devolve dois Apoiadores
- **THEN** duas linhas aparecem, cada uma com avatar, a identificação, o nível de sustento e o
  total em moedas

#### Scenario: Quem não teve aporte homologado não está lá

- **WHEN** a seção de Apoiadores é aberta
- **THEN** nenhum Apoiador sem aporte homologado aparece, e nenhum espaço vazio o anuncia

#### Scenario: A seção não é um pódio

- **WHEN** a seção de Apoiadores é aberta com Apoiadores de totais diferentes
- **THEN** as linhas aparecem em ordem alfabética, sem posição, pódio ou comparação por valor,
  e nenhum controle oferece ordenar por valor

#### Scenario: A página traz os desafios propostos com a efetividade

- **WHEN** o visitante abre a página de um Apoiador que propôs um desafio extra concluído
- **THEN** a página traz a trilha, o período e quantos concluíram, e nenhum dado de quem
  concluiu

### Requirement: A Área do Apoiador Desenvolvedor é seção da vitrine e reúne quatro coisas

A App 06 SHALL oferecer a **Área do Apoiador Desenvolvedor** em endereço próprio, pública e sem
login, como **seção da vitrine** — nunca uma nona aplicação (`RN-03-29`).

A área SHALL reunir, na mesma tela, as quatro coisas do `RF-03-67`: o **link da documentação**
publicada com MkDocs, o **link da documentação da API** — a interface Swagger que o núcleo
publica fora de `/v1`, aberta e sem chave —, o **formulário de solicitação de chave** e o
**link do repositório no GitHub** (decisão do fundador de 2026-11-06).

A área NEVER SHALL pedir login, cadastro ou qualquer dado do visitante fora dos campos do
formulário de chave, e NEVER SHALL oferecer conversa com assistente.

#### Scenario: A área abre com as quatro coisas

- **WHEN** um visitante abre a Área do Apoiador Desenvolvedor
- **THEN** a tela traz o link da documentação, o link da documentação da API, o formulário de
  chave e o link do repositório, sem pedir login

#### Scenario: O link da documentação da API aponta a interface do núcleo

- **WHEN** o visitante aciona o link da documentação da API
- **THEN** ele abre, em nova aba, a interface Swagger do núcleo configurado para a vitrine, sem
  chave

#### Scenario: A área não oferece assistente

- **WHEN** a área abre
- **THEN** não há chat, mensagem de abertura nem campo de pergunta, e nenhuma consulta a
  assistente é enviada ao núcleo

### Requirement: O formulário de chave pede quem é, o contato e o que se pretende construir

O formulário de solicitação de chave SHALL pedir o **solicitante**, o **contato** e **o que se
pretende construir**, com a instituição opcional, e SHALL declarar na própria tela que o envio
**não emite chave nenhuma e não cria cadastro**: gera registro na fila de avaliação da App 03,
avaliada por Admin (`RF-03-73`, `RF-03-74`, `RN-03-32`).

O envio SHALL confirmar o registro com o **protocolo e o prazo**, e NEVER SHALL devolver chave,
segredo, arquivo ou acesso.

#### Scenario: O envio devolve protocolo e prazo, nunca chave

- **WHEN** o visitante envia o formulário de solicitação de chave completo
- **THEN** a tela confirma o registro com o protocolo e o prazo, e nenhuma chave nem segredo é
  devolvido

#### Scenario: A tela declara o que a solicitação não faz

- **WHEN** o visitante abre o formulário de chave
- **THEN** a tela declara que o envio não emite chave nem cria cadastro, e que quem avalia e
  emite é um Admin na gestão

### Requirement: O formulário de chave não encontra espera crescente

O envio repetido do formulário de solicitação de chave NEVER SHALL encontrar espera crescente
nem recusa por origem, porque nova solicitação é sempre possível (`RN-03-35`). A tela NEVER
SHALL anunciar espera para essa superfície.

#### Scenario: Enviar de novo não encontra espera

- **WHEN** a mesma pessoa envia o formulário de chave mais de uma vez seguida
- **THEN** cada envio é registrado normalmente, sem espera anunciada nem recusa por origem

### Requirement: A área informa os dois prazos e o que a chave é

A área SHALL informar o prazo de **7 dias** para a resposta à solicitação e os **30 dias** para
apresentar a URL do que foi construído, contados da emissão (`RF-03-75`).

A área SHALL declarar que **a API não responde sem chave** e que a **chave não amplia direito
de escrita**: o contrato de somente leitura vale igual para toda aplicação de terceiro
(`RF-03-76`).

#### Scenario: Os dois prazos estão na tela

- **WHEN** o visitante lê a área
- **THEN** ela informa os 7 dias da resposta e os 30 dias da apresentação da URL

#### Scenario: A tela declara o que a chave é e o que não é

- **WHEN** o visitante lê a área
- **THEN** ela declara que sem chave a API não responde e que a chave não amplia direito de
  escrita

### Requirement: A área oferece o caminho de apresentar a URL do que foi construído

A área SHALL oferecer a apresentação da **URL** do que foi construído, identificada pelo
**identificador da chave** que o solicitante recebeu na emissão, dentro do prazo (`RF-03-77`).

A tela NEVER SHALL pedir o segredo da chave, e SHALL mostrar a recusa que o núcleo declarar —
prazo vencido, chave inexistente ou identificador que não confere — com a causa dita como o que
é (documento 99 §6 invariante 25).

#### Scenario: A URL apresentada no prazo é aceita

- **WHEN** quem recebeu a chave informa o identificador dela e a URL, dentro do prazo
- **THEN** a tela confirma a apresentação

#### Scenario: A tela nunca pede o segredo

- **WHEN** o visitante abre a apresentação da URL
- **THEN** a tela pede o identificador da chave e a URL, e em momento nenhum o segredo

#### Scenario: A recusa do núcleo aparece como o que é

- **WHEN** a apresentação é recusada por prazo vencido ou por identificador que não confere
- **THEN** a tela mostra a causa que o núcleo declarou, sem disfarçá-la de outra coisa

### Requirement: O "Entrar" é da abertura, e pergunta qual persona está entrando

A App 06 SHALL apresentar o botão **"Entrar"** na **abertura**, dentro do herói, e NEVER
SHALL apresentá-lo em outra tela pública. Ao ser acionado ele SHALL perguntar **quem está
entrando**, apresentando as personas que têm aplicação: Guerreiro(a), responsável, Mestre,
Apoiador, gestão e o **aparelho da aula**.

Quem está em outra tela pública SHALL alcançar a entrada pela **marca do projeto**, que leva
à abertura em toda tela. (`RF-03-58`, PRD-03 §5.9, documento 03 §8; decisão do fundador de
2026-10-10)

#### Scenario: O botão está na abertura

- **WHEN** o visitante abre a raiz do domínio
- **THEN** o botão "Entrar" está visível, no herói

#### Scenario: Nenhuma outra tela pública traz o botão

- **WHEN** o visitante percorre os outros recortes e as demais telas públicas
- **THEN** nenhuma delas apresenta um "Entrar"

#### Scenario: A marca leva de volta à abertura

- **WHEN** o visitante está em outra tela pública e quer entrar
- **THEN** a marca do projeto, presente em toda tela, o leva à abertura, onde o "Entrar"
  está

#### Scenario: O botão pergunta antes de encaminhar

- **WHEN** o visitante aciona "Entrar"
- **THEN** a vitrine pergunta qual persona está entrando, sem encaminhar ninguém antes da
  resposta

#### Scenario: A pergunta apresenta as seis personas que têm aplicação

- **WHEN** a pergunta do "Entrar" é apresentada
- **THEN** ela oferece Guerreiro(a), responsável, Mestre, Apoiador, gestão e o aparelho da
  aula, sem escolha pré-marcada

### Requirement: A vitrine não apresenta seção de poderes nem página de poder

A App 06 NEVER SHALL apresentar seção de poderes, card de poder ou página individual de poder.
O poder continua existindo como atributo público do Guerreiro(a), no card e na página dele, e
`GET /v1/vitrine/poderes` continua pública para quem constrói sobre a API — o que sai é a tela.
(`RF-03-02`, `RF-03-39`, decisão do fundador de 2026-10-11)

#### Scenario: A abertura não traz seção de poderes

- **WHEN** a raiz do domínio é aberta
- **THEN** nenhuma seção de poderes aparece, e nenhuma seção promete página de poder

#### Scenario: O poder segue aparecendo no Guerreiro(a)

- **WHEN** o visitante abre a página individual de um Guerreiro(a) com autorização vigente
- **THEN** os poderes dele continuam apresentados, com os níveis, como atributo da pessoa

#### Scenario: A rota pública de poderes continua respondendo

- **WHEN** uma aplicação de terceiro com chave válida consulta a leitura pública de poderes
- **THEN** o núcleo responde como antes, sem depender de a vitrine ter seção para isso

### Requirement: "Contatos" exibe o texto publicado que o núcleo devolve

A App 06 SHALL exibir a seção **"Contatos"** com o texto publicado, na ordem do recorte, sem
publicidade nem patrocínio. A exibição SHALL vir do que o núcleo devolve, e nenhum valor SHALL
ficar escrito na aplicação. (`RF-03-45`, `RN-03-21`)

#### Scenario: "Contatos" mostra o que o Admin publicou

- **WHEN** o visitante abre "Contatos" com o texto publicado
- **THEN** a tela mostra o texto publicado, sem depender de nova versão da aplicação

#### Scenario: Seção não publicada diz isso

- **WHEN** "Contatos" não tem texto publicado
- **THEN** a tela diz que o conteúdo ainda não foi publicado

### Requirement: A vitrine não apresenta tela de "Como apoiar", e a chave PIX fica na porta

A App 06 NEVER SHALL exibir a seção **"Como apoiar"**, em recorte nenhum. A seção continua
existindo no núcleo, gravável por Admin e legível na leitura pública: o que sai é a tela. A
**chave PIX** da pessoa jurídica vinculada e as **necessidades de recurso em aberto** SHALL ser
oferecidas na **porta do convite**. (`RF-03-43`, `RF-03-45`, `RF-03-46`, `RF-03-47`, decisões do
fundador de 2026-10-11 e 2026-11-10)

#### Scenario: Nenhuma tela pública apresenta "Como apoiar"

- **WHEN** o visitante percorre a vitrine inteira, em qualquer recorte
- **THEN** nenhuma tela apresenta a seção "Como apoiar", e nenhuma navegação a oferece

#### Scenario: O Admin continua publicando "Como apoiar"

- **WHEN** um Admin publica o texto de "Como apoiar"
- **THEN** a publicação é aceita e fica legível pelo núcleo, como antes, sem tela pública que
  a apresente

#### Scenario: A chave PIX continua alcançável pelo visitante

- **WHEN** o visitante quer doar e não encontra mais a seção "Como apoiar"
- **THEN** a chave PIX e o titular continuam oferecidos na porta do convite

### Requirement: A linha do portfólio abre a produção na própria linha

A App 06 SHALL permitir que o visitante **abra a produção** de um item do acervo **na própria
linha**, sem sair da seção e sem endereço novo: a criação não tem página individual. Ao abrir,
SHALL exibir a **imagem**, o **áudio**, o **vídeo** ou o **texto**; o **link externo** SHALL
sair como link de saída e o **arquivo**, como transferência. Os bytes SHALL ser pedidos à rota
pública **da fonte do item** — criação original, comprovação do prático ou customização do kit.
Fechar SHALL devolver a linha ao estado recolhido. (`RF-03-85`, `RF-03-88`, `RF-03-03`)

A **imagem** aberta na linha SHALL ser um controle que, acionado por toque, clique ou teclado,
a abre **inteira, sem corte, no maior tamanho que a tela comporta**, sobre a página; fecha pelo
botão **"Fechar"**, pela tecla `Esc` e pelo toque fora dela, devolvendo o foco à imagem.
Ampliar NEVER SHALL buscar os bytes de novo, recolher a linha nem gravar coisa alguma no
aparelho, e o **vídeo** NEVER SHALL ganhar a ampliação. (`RF-03-85`, `RN-03-22`, decisão do
fundador de 2026-11-14)

#### Scenario: A imagem abre na linha

- **WHEN** o visitante abre a produção de um item do tipo imagem
- **THEN** a imagem aparece na própria linha, com texto alternativo, e a lista continua visível

#### Scenario: Tocar na imagem a abre em tela cheia

- **WHEN** o visitante toca ou clica na imagem aberta na linha de um item do acervo, de
  qualquer das três fontes
- **THEN** a imagem abre inteira, sem corte, no maior tamanho que a tela comporta, sem nova
  busca ao núcleo

#### Scenario: A imagem ampliada fecha e devolve o foco

- **WHEN** a imagem está ampliada e o visitante aciona "Fechar", tecla `Esc` ou toca fora dela
- **THEN** a imagem ampliada fecha, o foco volta à imagem na linha e a produção segue aberta

#### Scenario: O vídeo não amplia

- **WHEN** o visitante abre a produção de um item do tipo vídeo
- **THEN** o vídeo fica na moldura com os controles nativos, sem controle de ampliar

#### Scenario: O áudio e o vídeo abrem com controles

- **WHEN** o visitante abre a produção de um item do tipo áudio ou vídeo
- **THEN** ela aparece na linha com controles de reproduzir e pausar, e nada toca sozinho

#### Scenario: A customização abre a mídia do kit

- **WHEN** o visitante abre a produção de um registro de customização do kit aprovado, do tipo
  imagem ou vídeo
- **THEN** a mídia vem da rota pública da customização e aparece na própria linha, e não pela
  rota de outra fonte

#### Scenario: O texto abre na linha

- **WHEN** o visitante abre a produção de um item do tipo texto
- **THEN** o corpo do texto aparece na própria linha

#### Scenario: O link externo sai como link

- **WHEN** o item é do tipo link externo
- **THEN** a linha oferece um link de saída para o endereço, e não embute conteúdo de terceiro

#### Scenario: O arquivo sai como transferência

- **WHEN** o item é do tipo arquivo
- **THEN** a linha oferece a transferência do arquivo, sem tentar exibi-lo

#### Scenario: Fechar devolve a linha ao estado recolhido

- **WHEN** o visitante abriu a produção de um item e aciona o fechar
- **THEN** a linha volta a exibir só título, data, trilha e autoria

#### Scenario: O que foi aberto não é gravado no aparelho

- **WHEN** o visitante abre a produção de um item e recarrega a página
- **THEN** todas as linhas voltam recolhidas, e nada da navegação dele foi gravado no aparelho

### Requirement: A produção que o núcleo não serve não vira linha quebrada

Quando a produção de um item não puder ser servida, a App 06 SHALL dizê-lo em **linguagem
simples** na própria linha, mantendo título, data, trilha e autoria à vista, e NEVER SHALL
revelar o motivo da recusa do núcleo — que a autorização caiu, ou que o Mestre não a tornou
publicável. (`RF-03-85`, `RN-03-02`)

#### Scenario: A mídia indisponível é dita em linguagem simples

- **WHEN** o visitante abre a produção de um item e o núcleo não a serve
- **THEN** a linha diz, em linguagem simples, que a produção não está disponível agora, e segue
  exibindo título, data, trilha e autoria

### Requirement: A coluna de criações originais da carta lista o acervo com título e data

Na carta do Guerreiro(a), a coluna "Criações originais" SHALL listar o **acervo público** dele —
a criação da culminância, as comprovações aprovadas do prático e os registros aprovados da
customização do kit —, um item por linha, com o **título** e a **data** de aprovação, do mais
recente ao mais antigo. O título SHALL seguir o `RN-03-43` e, na customização, SHALL ser a
descrição do Guerreiro(a). A coluna NEVER SHALL abrir a produção: é o resumo, e a produção abre
no portfólio abaixo da carta. (`RF-03-05`, `RF-03-86`, `RF-03-88`, `RN-03-43`, decisão do
fundador, 2026-11-07)

#### Scenario: A comprovação aprovada aparece na carta

- **WHEN** o visitante abre a página de um Guerreiro(a) que só tem comprovações aprovadas do
  prático
- **THEN** a coluna "Criações originais" lista cada uma pelo título curto do desafio e pela data,
  e não diz que não há criação validada

#### Scenario: A customização aprovada aparece na carta

- **WHEN** o visitante abre a página de um Guerreiro(a) que tem registro de customização do kit
  aprovado
- **THEN** a coluna "Criações originais" o lista pela descrição e pela data de aprovação

#### Scenario: A criação da culminância aparece pelo nome da trilha

- **WHEN** o Guerreiro(a) tem a criação da culminância validada
- **THEN** a coluna a lista com o nome da trilha como título e a data de validação

#### Scenario: A coluna abre pelo item mais recente

- **WHEN** a coluna lista mais de um item
- **THEN** o mais recente vem primeiro

#### Scenario: Sem item no acervo público, a coluna diz que não há

- **WHEN** o Guerreiro(a) não tem item aprovado e autorizado no acervo
- **THEN** a coluna diz em uma frase que não há criação original ainda

### Requirement: A página do Guerreiro(a) mantém o portfólio abaixo da carta, com a linha da vitrine

A página do Guerreiro(a) SHALL manter o **portfólio** abaixo da carta, com os mesmos itens da
coluna, na mesma ordem, e cada item na **linha do portfólio da vitrine**: título, data, trilha
fora da criação da culminância e autoria por nick. A linha SHALL **abrir a produção** como a
linha do portfólio da vitrine, também na customização do kit. (`RF-03-87`, `RF-03-85`,
`RF-03-88`, `RN-03-43`, decisão do fundador, 2026-11-07)

#### Scenario: O portfólio da página traz as duas fontes

- **WHEN** o visitante abre a página de um Guerreiro(a) com uma criação da culminância e uma
  comprovação aprovada
- **THEN** o portfólio abaixo da carta traz as duas, a mais recente primeiro

#### Scenario: O portfólio da página traz a customização aprovada

- **WHEN** o visitante abre a página de um Guerreiro(a) com um registro de customização do kit
  aprovado
- **THEN** o portfólio abaixo da carta o traz pela descrição, com a trilha do kit e a data, e a
  mídia abre na própria linha

#### Scenario: A linha da página abre a produção

- **WHEN** o visitante aciona a produção de uma linha do portfólio da página
- **THEN** a produção abre na própria linha, como no portfólio da vitrine

#### Scenario: A linha da página é a da vitrine

- **WHEN** um item aparece no portfólio da página e no portfólio da vitrine
- **THEN** as duas linhas trazem o mesmo título, data, trilha e autoria

### Requirement: Toda página individual traz a chamada "Quero apoiar", sem ação de acompanhar

A App 06 SHALL apresentar a chamada **"Quero apoiar"** nas **quatro** páginas individuais —
Guerreiro(a), comunidade, Mestre e Apoiador —, abrindo a porta do convite sem cadastro, login
ou dado do visitante. A página NEVER SHALL oferecer ação de **acompanhar** ou **favoritar**. O
**endereço** da porta NEVER SHALL mudar com o rótulo. (`RF-03-39`, `RF-03-42`, `RN-03-16`,
PRD-03 §5.5, decisões do fundador de 2026-10-11 e 2026-11-10)

#### Scenario: A página do Guerreiro(a) convida, sem acompanhar

- **WHEN** o visitante abre a página individual de um Guerreiro(a) com autorização vigente
- **THEN** a página traz a chamada "Quero apoiar" e nenhum botão "Quero acompanhar"

#### Scenario: A página da comunidade convida, sem acompanhar

- **WHEN** o visitante abre a página de uma Comunidade Virtual
- **THEN** a página traz a chamada "Quero apoiar" e nenhum botão "Quero acompanhar"

#### Scenario: A página do Mestre convida, sem acompanhar

- **WHEN** o visitante abre a página individual de um Mestre
- **THEN** a página traz a chamada "Quero apoiar" e nenhum botão "Quero acompanhar"

#### Scenario: A página do Apoiador convida, sem acompanhar

- **WHEN** o visitante abre a página individual de um Apoiador
- **THEN** a página traz a chamada "Quero apoiar" e nenhum botão "Quero acompanhar"

#### Scenario: O endereço da porta não mudou com o rótulo

- **WHEN** o visitante aciona a chamada "Quero apoiar", em qualquer tela que a traga
- **THEN** a porta abre no mesmo endereço público de antes, e nenhum endereço anterior fica
  sem resposta

### Requirement: A vitrine publica a necessidade da recompensa com a trilha

A App 06 SHALL publicar também a necessidade da **recompensa de marco**, com tipo de recurso,
quantidade que falta, valor em moedas, comunidade, ponto de apoio e a **trilha** no lugar da
data e do horário da aula, sem reais e sem pessoa, como a da aula. (`RF-03-47`, `RF-07-54`,
`RN-03-18`)

#### Scenario: A necessidade da recompensa sai com a trilha

- **WHEN** a vitrine publica uma necessidade de recompensa
- **THEN** a linha traz tipo de recurso, quantidade que falta, valor em moedas, comunidade,
  ponto de apoio e a trilha, sem data nem horário de aula

### Requirement: A listagem de Comunidades Virtuais exibe o mapa com o contorno de cada uma

A seção Comunidades Virtuais da App 06 SHALL exibir um **mapa** com o **contorno** e o **nome** de
cada comunidade que tenha contorno cadastrado, e o contorno SHALL abrir a página daquela
comunidade. Comunidade sem contorno SHALL seguir na lista e NEVER SHALL ser apresentada no mapa
como falha; sem nenhum contorno cadastrado, o mapa NEVER SHALL ser desenhado vazio. O mapa
SHALL **complementar** a lista e a representação visual genérica, NEVER as substituir.
(`RF-03-89`, `RF-03-90`, `RN-03-46`)

#### Scenario: Comunidade com contorno aparece no mapa com o nome

- **WHEN** o visitante abre a seção e uma comunidade tem contorno
- **THEN** o mapa desenha aquele contorno com o nome da comunidade

#### Scenario: O contorno abre a página da comunidade

- **WHEN** o visitante toca o contorno de uma comunidade no mapa
- **THEN** a vitrine abre a página daquela comunidade, no endereço próprio dela

#### Scenario: Sem contorno cadastrado, não há mapa vazio

- **WHEN** nenhuma comunidade tem contorno
- **THEN** a seção mostra a lista como antes, sem mapa e sem aviso de erro

### Requirement: A página da comunidade exibe o mapa com o contorno dela em destaque

A página da comunidade SHALL exibir o mapa enquadrado no **contorno dela**, em destaque, junto da
representação visual genérica, que SHALL permanecer. Comunidade sem contorno SHALL ter a página
como antes, sem mapa. (`RF-03-91`, `RF-03-20`, `RN-03-46`)

#### Scenario: Página de comunidade com contorno mostra o mapa

- **WHEN** o visitante abre a página de uma comunidade com contorno
- **THEN** o mapa aparece enquadrado no contorno dela, e a representação visual genérica segue na
  página

#### Scenario: Comunidade recém-criada aparece com nome e contorno

- **WHEN** a comunidade tem contorno e nenhum registro
- **THEN** a página mostra o território vazio e o mapa com o contorno, sem erro

### Requirement: O fundo do mapa é servido pela plataforma, com crédito e licença do OSM

O fundo de ruas e quadras SHALL ser um recorte do OSM que cobre o **município de Salvador**,
servido pela **própria App 06**; o mapa NEVER SHALL fazer requisição a servidor de mapas de
terceiros — fundo, estilo, fonte ou ícone. O mapa SHALL exibir o crédito "© colaboradores do
OpenStreetMap" e a licença **ODbL**. O mapa SHALL desenhar só o contorno da comunidade e NEVER
SHALL mostrar ponto de coleta, local abaixo da comunidade ou coletor. (`RF-03-92`, `RN-03-44`,
`RN-03-45`)

#### Scenario: Crédito e licença acompanham o mapa

- **WHEN** qualquer mapa da vitrine é exibido
- **THEN** o crédito "© colaboradores do OpenStreetMap" e a licença ODbL aparecem junto dele

#### Scenario: Nenhum recurso do mapa vem de terceiro

- **WHEN** o mapa monta o fundo
- **THEN** o recorte, o estilo e os demais recursos do mapa são lidos da origem da própria App 06

#### Scenario: O mapa não desenha nada além do contorno

- **WHEN** o mapa é montado para uma comunidade com locais e registros
- **THEN** o que se sobrepõe ao fundo é só o contorno e o nome dela, sem local, ponto ou coletor
