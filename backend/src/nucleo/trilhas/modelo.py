import enum
import uuid
from datetime import datetime

from sqlalchemy import (
    ARRAY,
    Boolean,
    CheckConstraint,
    DateTime,
    Enum,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    Uuid,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import ExcludeConstraint
from sqlalchemy.orm import Mapped, mapped_column

from ..autoria import ComAutoria
from ..banco import Base
from ..criacoes_originais.modelo import TipoDeProducaoDaCriacaoOriginal


class SituacaoDaTrilha(enum.StrEnum):
    rascunho = "rascunho"
    publicada = "publicada"
    despublicada = "despublicada"


class Trilha(Base, ComAutoria):
    """Trilha de autoria de um Mestre, vinculada a um poder do catálogo,
    bem comum da plataforma — **sem** coluna de comunidade (`RN-01-42`,
    design — decisões). O ciclo de publicação e as travas dele são do
    PRD-09; aqui nasce só a situação. `ComAutoria.autor_id` é o Mestre autor
    contra o qual a posse é conferida (`trilhas.regra.conferir_posse_da_trilha`).

    `motivo_da_situacao`, `autor_da_situacao_id`, `papel_do_autor_da_situacao`
    e `situacao_alterada_em` guardam a procedência da última mudança de
    situação — publicação, despublicação ou republicação —, separada da
    autoria do cadastro já gravada por `ComAutoria`, no mesmo padrão do
    `PontoDeApoio` (`RF-09-10`, `RF-09-11`, design — decisões 3).
    """

    __tablename__ = "trilha"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    nome: Mapped[str] = mapped_column(String(128), nullable=False)
    objetivo: Mapped[str] = mapped_column(Text, nullable=False)
    area_do_conhecimento: Mapped[str] = mapped_column(String(128), nullable=False)
    poder_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("poder.id"), nullable=False)
    situacao: Mapped[SituacaoDaTrilha] = mapped_column(
        Enum(SituacaoDaTrilha, native_enum=False, length=16),
        nullable=False,
        default=SituacaoDaTrilha.rascunho,
    )
    motivo_da_situacao: Mapped[str | None] = mapped_column(Text, nullable=True)
    autor_da_situacao_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("persona.id"), nullable=True
    )
    papel_do_autor_da_situacao: Mapped[str | None] = mapped_column(String(32), nullable=True)
    situacao_alterada_em: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )


class InscricaoNaTrilha(Base):
    """Fato de que o Guerreiro(a) entrou no percurso de uma trilha — ato
    dele, nunca lançamento de terceiro (documento 11 §2.1, `RF-05-09`,
    `RN-05-43`, `RN-05-44`). Guarda só o par e o momento: não se desfaz,
    não tem situação e não obriga a concluir, no mesmo padrão de `Nivel`.
    A trilha publicada é conferida por quem grava (`trilhas.regra.
    inscrever_na_trilha`), nunca por esta tabela.
    """

    __tablename__ = "inscricao_na_trilha"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    guerreiro_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("persona.id"), nullable=False)
    trilha_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("trilha.id"), nullable=False)
    momento: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    __table_args__ = (
        UniqueConstraint(
            "guerreiro_id", "trilha_id", name="uq_inscricao_na_trilha_guerreiro_id_trilha_id"
        ),
    )


class TipoDeDesafioDeDesbloqueio(enum.StrEnum):
    quiz = "quiz"
    pratico = "pratico"


class EtapaDoCiclo(enum.StrEnum):
    abertura = "abertura"
    desenvolvimento = "desenvolvimento"
    marcos = "marcos"
    fechamento = "fechamento"


class Missao(Base, ComAutoria):
    """Menor unidade de progressão da trilha (documento 11 §2.2). A posição
    tem unicidade adiável (`ex_missao_vigente_trilha_id_posicao`) para que o PRD-09
    reordene as missões numa única transação, sem migração nova
    (`RF-09-02`, design — decisões). A sondagem é declarada em `e_sondagem`,
    nunca deduzida da posição, e o índice único parcial admite no máximo uma
    por trilha. A missão excluída é **carimbada** em `removida_em`, nunca
    apagada: fatos do Guerreiro(a) a apontam (`RN-09-58`). As duas
    unicidades valem só entre as vigentes — a de posição como restrição de
    exclusão, porque índice parcial não é adiável (design — decisão 2).
    `cadencia_de_retomada` é a lista de dias contados do desbloqueio
    (`RF-09-101`, design — decisões 3); anulável porque a retomada é
    opcional (`RF-09-83`).
    """

    __tablename__ = "missao"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    trilha_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("trilha.id"), nullable=False)
    titulo: Mapped[str] = mapped_column(String(128), nullable=False)
    posicao: Mapped[int] = mapped_column(Integer, nullable=False)
    nivel_de_dificuldade: Mapped[int] = mapped_column(Integer, nullable=False)
    obrigatoria: Mapped[bool] = mapped_column(Boolean, nullable=False)
    e_sondagem: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    etapa_do_ciclo: Mapped[EtapaDoCiclo] = mapped_column(
        Enum(EtapaDoCiclo, native_enum=False, length=16), nullable=False
    )
    cadencia_de_retomada: Mapped[list[int] | None] = mapped_column(ARRAY(Integer), nullable=True)
    # Os materiais que a aula da missão pede — só nomes, na ordem declarada
    # pelo Mestre autor; lista vazia é missão sem materiais (`RF-09-140`,
    # `RN-09-61`).
    materiais: Mapped[list[str]] = mapped_column(
        ARRAY(Text), nullable=False, default=list, server_default=text("'{}'")
    )
    # O desafio de desbloqueio, declarado pelo Mestre autor (`RF-09-26`,
    # `RF-09-118`): o tipo fica aqui, porque é ele que diz se a missão tem
    # desafio e de que natureza. No **quiz**, as perguntas são linhas de
    # `PerguntaDoDesbloqueio` e o enunciado desce para cada uma; no
    # **prático**, `desafio_de_desbloqueio_enunciado` descreve o que o
    # Guerreiro(a) precisa cumprir (design — decisão 2).
    tipo_do_desafio_de_desbloqueio: Mapped[TipoDeDesafioDeDesbloqueio | None] = mapped_column(
        Enum(TipoDeDesafioDeDesbloqueio, native_enum=False, length=16), nullable=True
    )
    desafio_de_desbloqueio_enunciado: Mapped[str | None] = mapped_column(Text, nullable=True)
    # Só o **prático** declara os três abaixo (`RF-09-129` a `RF-09-131`): a
    # forma de comprovação que o Mestre autor aceita, o critério sob o qual
    # vai julgar e o título curto que a vitrine exibe ao lado do nick. A
    # forma reusa o enum da entrega do Guerreiro(a), em vez de uma segunda
    # lista dos mesmos seis valores (design — decisão 3), e o título é campo
    # próprio, nunca o enunciado, que é texto livre sem teto (`RN-09-51`).
    # Anuláveis sem _backfill_: o prático declarado antes desta exigência
    # segue valendo até ser redeclarado (`RN-09-50`, design — decisão 4).
    desafio_pratico_forma_de_comprovacao: Mapped[TipoDeProducaoDaCriacaoOriginal | None] = (
        mapped_column(
            Enum(TipoDeProducaoDaCriacaoOriginal, native_enum=False, length=16), nullable=True
        )
    )
    desafio_pratico_criterio_de_aceite: Mapped[str | None] = mapped_column(Text, nullable=True)
    desafio_pratico_titulo_curto: Mapped[str | None] = mapped_column(String(60), nullable=True)
    # O kit que o prático apresenta: uma recompensa de marco da mesma trilha,
    # opcional. Aprovado o prático, a comprovação é o primeiro registro do kit
    # e abre a customização dele (`RF-09-141`, documento 11 §2.2). O núcleo
    # não distingue kit de camisa ou livro — vale a declaração do Mestre autor.
    desafio_pratico_kit_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid,
        ForeignKey(
            "recompensa_de_marco.id", use_alter=True, name="fk_missao_desafio_pratico_kit_id"
        ),
        nullable=True,
    )
    # A atividade da missão marcada como o prático (`RF-09-155`, decisão do
    # fundador de 2026-12-14): o enunciado passa a ser o título e a descrição
    # dela, e lançar o resultado dela é o julgamento. Ponteiro da missão, e
    # não marca na atividade, para que "uma por missão" saia do desenho.
    # Prático com este campo nulo é o legado, que migra à mão (`RN-09-69`).
    atividade_do_pratico_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid,
        ForeignKey("atividade.id", use_alter=True, name="fk_missao_atividade_do_pratico_id"),
        nullable=True,
    )

    removida_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    __table_args__ = (
        ExcludeConstraint(
            ("trilha_id", "="),
            ("posicao", "="),
            name="ex_missao_vigente_trilha_id_posicao",
            using="btree",
            where=text("removida_em IS NULL"),
            deferrable=True,
            initially="IMMEDIATE",
        ),
        Index(
            "uq_missao_sondagem_por_trilha",
            "trilha_id",
            unique=True,
            postgresql_where=text("e_sondagem AND removida_em IS NULL"),
        ),
    )


# As quatro alternativas do documento 11 §2.2 viram quatro colunas, como em
# `quiz.modelo.PerguntaDeQuiz`: "exatamente quatro" é estrutura da tabela, e
# não validação (`RF-09-118`).
PRIMEIRA_ALTERNATIVA_DO_DESBLOQUEIO = 1
TOTAL_DE_ALTERNATIVAS_DO_DESBLOQUEIO = 4
# Guarda de entrada da resposta falada da sondagem: cinco segundos de fala
# ficam muito abaixo disto (design — decisão 7). Não é regra de produto.
LIMITE_DA_RESPOSTA_FALADA = 500


class PerguntaDoDesbloqueio(Base):
    """Pergunta do desafio de desbloqueio em forma de quiz, declarada pelo
    Mestre autor (`RF-09-118`). Sem limite de quantidade por missão, e a
    `ordem` preserva a sequência em que ele as dispôs. Não se confunde com
    `quiz.modelo.PerguntaDeQuiz`, que é do banco do Mestre e serve a
    partidas do Quiz ao Vivo: esta pertence à missão.

    Redeclarar o desafio **substitui** as perguntas, mas nunca as apaga: a
    substituída recebe `substituida_em` e sai da leitura, para que a
    submissão já gravada siga apontando o que o Guerreiro(a) respondeu
    (`RN-05-47`, design — decisão 4). Por isso a unicidade de (missão,
    ordem) é índice **parcial** sobre as vigentes.

    A imagem opcional é coluna daqui, como `ConteudoDaMissao` faz com o
    arquivo dele: uma por pergunta, e só a referência — os bytes nunca
    entram na tabela (`RF-09-119`, design — decisão 1).
    """

    __tablename__ = "pergunta_do_desbloqueio"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    missao_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("missao.id"), nullable=False)
    ordem: Mapped[int] = mapped_column(Integer, nullable=False)
    enunciado: Mapped[str] = mapped_column(Text, nullable=False)
    alternativa_1: Mapped[str] = mapped_column(Text, nullable=False)
    alternativa_2: Mapped[str] = mapped_column(Text, nullable=False)
    alternativa_3: Mapped[str] = mapped_column(Text, nullable=False)
    alternativa_4: Mapped[str] = mapped_column(Text, nullable=False)
    alternativa_correta: Mapped[int] = mapped_column(Integer, nullable=False)
    # `imagem_referencia` só é gravada quando a regra apura no armazenamento
    # o tamanho e o tipo reais do envio — nunca ao abrir a sessão.
    imagem_referencia: Mapped[str | None] = mapped_column(String(512), nullable=True)
    imagem_tipo: Mapped[str | None] = mapped_column(String(128), nullable=True)
    imagem_tamanho: Mapped[int | None] = mapped_column(Integer, nullable=True)
    substituida_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    __table_args__ = (
        CheckConstraint(
            "alternativa_correta BETWEEN "
            f"{PRIMEIRA_ALTERNATIVA_DO_DESBLOQUEIO} AND {TOTAL_DE_ALTERNATIVAS_DO_DESBLOQUEIO}",
            name="ck_pergunta_do_desbloqueio_alternativa_correta",
        ),
        Index(
            "uq_pergunta_do_desbloqueio_missao_id_ordem",
            "missao_id",
            "ordem",
            unique=True,
            postgresql_where=text("substituida_em IS NULL"),
        ),
        Index("ix_pergunta_do_desbloqueio_missao_id", "missao_id"),
    )


class SubmissaoDoDesbloqueio(Base):
    """Toda tentativa do desafio de desbloqueio, a que passa e a que não
    passa, na sondagem como nas demais missões (`RN-05-47`). É histórico ao
    lado de `DesbloqueioDaMissao`, que segue sendo o fato único por par:
    repetir acrescenta uma linha aqui e nunca sobrescreve as anteriores
    (design — decisão 1). `acertos` e `total` valem para o quiz; no prático
    nascem em zero, porque não há o que aferir.
    """

    __tablename__ = "submissao_do_desbloqueio"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    guerreiro_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("persona.id"), nullable=False)
    missao_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("missao.id"), nullable=False)
    momento: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    acertos: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    total: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    __table_args__ = (
        Index("ix_submissao_do_desbloqueio_guerreiro_id_missao_id", "guerreiro_id", "missao_id"),
    )


class RespostaDaSubmissao(Base):
    """O que o Guerreiro(a) respondeu em cada pergunta de uma submissão, e
    se acertou (`RN-05-47`). É o grão que a medida do ciclo lê ao comparar a
    sondagem com os desbloqueios (documento 10 §3); esta fatia grava, não
    lê.

    Na sondagem, a resposta pode vir **falada** e sem alternativa — a
    transcrição literal de quando a fala não se ligou a nenhuma —, gravada
    como não acertada (`RF-05-98`, `RN-05-55`). Cada linha tem uma forma só.
    """

    __tablename__ = "resposta_da_submissao"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    submissao_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("submissao_do_desbloqueio.id"), nullable=False
    )
    pergunta_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("pergunta_do_desbloqueio.id"), nullable=False
    )
    alternativa_escolhida: Mapped[int | None] = mapped_column(Integer, nullable=True)
    resposta_falada: Mapped[str | None] = mapped_column(Text, nullable=True)
    acertou: Mapped[bool] = mapped_column(Boolean, nullable=False)

    __table_args__ = (
        UniqueConstraint(
            "submissao_id", "pergunta_id", name="uq_resposta_da_submissao_submissao_id_pergunta_id"
        ),
        CheckConstraint(
            "(alternativa_escolhida IS NULL) <> (resposta_falada IS NULL)",
            name="ck_resposta_da_submissao_forma_unica",
        ),
        Index("ix_resposta_da_submissao_submissao_id", "submissao_id"),
    )


class DesbloqueioDaMissao(Base):
    """Fato de que o Guerreiro(a) desbloqueou uma missão na própria trilha —
    nunca da equipe (design — decisão 1, documento 11 §2.2). Uma linha por
    par, com unicidade em (`guerreiro_id`, `missao_id`): no quiz, ela nasce
    já `cumpriu=True`, aferida e gravada na mesma transação da submissão;
    no desafio prático, ela nasce com `cumpriu` em aberto — a declaração
    do Guerreiro(a) de que cumpriu — e só vira desbloqueio de fato quando o
    Mestre autor julga (`julgado_por_id`, `julgado_em`).

    O julgamento do prático tem **dois vereditos** (`RF-09-133`): `cumpriu`
    abre a missão seguinte e credita os 5 pontos regulares do documento 11 §5,
    e `publicavel` diz se aquela entrega vai à vitrine pública — com um campo
    só, o Mestre teria de reprovar quem cumpriu e enquadrou mal, ou publicar o
    rosto da criança. `publicavel` só é aceito junto de `cumpriu` e só sobre
    declaração com comprovação gravada (`RN-09-52`).

    `motivo_do_julgamento` é o motivo em linguagem simples, exigido em todo
    veredito negativo e lido **pelo Guerreiro(a)** (`RF-09-134`, `RN-09-53`).
    É por causa dele que a reprovação **não apaga** a linha: apagá-la
    destruiria o motivo no mesmo ato em que nasce. Julgado que não cumpriu, a
    linha permanece com o veredito e o motivo, e entregar de novo **reabre a
    mesma declaração**, zerando os quatro campos do julgamento (`RN-09-54`,
    design — decisão 2). Nada aqui é reprovação persistida: o que fica é a
    devolutiva do Mestre, como `CriacaoOriginal.motivo_da_devolucao`, não uma
    contagem de fracassos (`RN-05-20`).

    `julgado_em` separa o julgado por esta regra do julgado **antes** dela: a
    linha antiga tem `cumpriu` verdadeiro com `julgado_em` nulo, e por isso
    não recebe crédito retroativo nem se rejulga (`RN-09-55`, design —
    decisão 3). A idempotência do crédito vem desse estado terminal, não de
    coluna própria.

    No prático, a declaração carrega a **comprovação** na forma que o Mestre
    autor aceitou (`RF-05-91`): `comprovacao` guarda o corpo do tipo texto ou
    o endereço do tipo link externo, e `comprovacao_referencia`,
    `comprovacao_tamanho` e `comprovacao_tipo_do_arquivo` guardam o arquivo
    dos quatro tipos de mídia, preenchidos só quando o envio conclui —
    espelhando `CriacaoOriginal` (design — decisões 1 e 4). `entrega_presencial`
    é a alternativa de quem não entrega pelo aparelho, e é coluna própria
    justamente para que "não entregou" e "vai entregar no encontro" não fiquem
    indistinguíveis (`RN-05-51`): **exatamente um** entre
    a comprovação e ela é preenchido. A comprovação é dado **desta** linha, e
    por isso a entrega nova a substitui sem limpeza própria; julgado que não
    cumpriu, ela **permanece** guardada, para o Guerreiro(a) rever o que
    entregou (`RN-05-52`, `RN-09-54`). Coluna anulável e sem *backfill*: o
    prático declarado antes desta regra segue valendo sem comprovação.
    """

    __tablename__ = "desbloqueio_da_missao"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    guerreiro_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("persona.id"), nullable=False)
    missao_id: Mapped[uuid.UUID] = mapped_column(Uuid, ForeignKey("missao.id"), nullable=False)
    momento: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    cumpriu: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    publicavel: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    motivo_do_julgamento: Mapped[str | None] = mapped_column(Text, nullable=True)
    julgado_por_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("persona.id"), nullable=True
    )
    julgado_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    comprovacao: Mapped[str | None] = mapped_column(Text, nullable=True)
    comprovacao_referencia: Mapped[str | None] = mapped_column(String(512), nullable=True)
    comprovacao_tamanho: Mapped[int | None] = mapped_column(Integer, nullable=True)
    comprovacao_tipo_do_arquivo: Mapped[str | None] = mapped_column(String(255), nullable=True)
    entrega_presencial: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    # A declaração do prático em equipe, feita uma vez pela equipe da aula e
    # gravada numa linha por integrante presente, com a mesma comprovação
    # (`RF-09-156`, `RF-04-85`). Nulos na declaração individual. A aula é a
    # da equipe, e é nela que o Resultado do julgamento fica (`RN-09-71`).
    equipe_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("equipe.id"), nullable=True
    )
    aula_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, ForeignKey("aula.id"), nullable=True)

    __table_args__ = (
        UniqueConstraint(
            "guerreiro_id", "missao_id", name="uq_desbloqueio_da_missao_guerreiro_id_missao_id"
        ),
    )


class ModalidadeDeAtividade(enum.StrEnum):
    individual = "individual"
    em_equipe = "em_equipe"
    em_equipe_com_familiar = "em_equipe_com_familiar"


class FormatoDeAtividade(enum.StrEnum):
    presencial = "presencial"
    on_line_assincrona = "on_line_assincrona"


class Atividade(Base, ComAutoria):
    """Pertence a uma missão (atividade de trilha) ou declara um poder
    (atividade avulsa, fora de trilha) — nunca as duas nem nenhuma, garantia
    que o `CheckConstraint` abaixo mantém no esquema, no mesmo formato que
    `PontoRegular` já aplica em código (`RF-02-29`, design — decisões 1, 2).
    Classificada nos três eixos ortogonais do documento 11 §4: modalidade e
    formato fechados nos valores do documento; natureza aberta, no mesmo
    padrão que `Consentimento.tipo` já firmou (design — decisões).

    `aula_id` é o vínculo opcional com o encontro em que a atividade
    presencial acontece — a programação do encontro que a equipe lê nasce
    daqui (`RF-09-69`, `RF-09-73`, documento 05 §4). Atividade on-line ou
    assíncrona nunca o declara; a recusa é de `trilhas.regra.criar_atividade`.

    Remover uma atividade a **carimba**, nunca a apaga: cinco tabelas a
    apontam — `resultado`, `producao_da_missao`, `partida_de_quiz`,
    `ocorrencia_de_conduta` e `equipe.atividade_corrente_id` — e `RF-09-47`
    veda editar ou remover Resultado gravado. A carimbada recebe
    `removida_em`, sai de toda leitura de autoria e de execução e permanece
    guardada para o fato que a nomeia, no mesmo padrão que
    `PerguntaDoDesbloqueio.substituida_em` já firmou (`RN-09-47`).
    """

    __tablename__ = "atividade"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    missao_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("missao.id"), nullable=True
    )
    poder_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, ForeignKey("poder.id"), nullable=True)
    titulo: Mapped[str] = mapped_column(String(128), nullable=False)
    descricao: Mapped[str | None] = mapped_column(Text, nullable=True)
    modalidade: Mapped[ModalidadeDeAtividade] = mapped_column(
        Enum(ModalidadeDeAtividade, native_enum=False, length=32), nullable=False
    )
    formato: Mapped[FormatoDeAtividade] = mapped_column(
        Enum(FormatoDeAtividade, native_enum=False, length=32), nullable=False
    )
    natureza: Mapped[str] = mapped_column(String(64), nullable=False)
    producao_esperada: Mapped[str] = mapped_column(Text, nullable=False)
    aula_id: Mapped[uuid.UUID | None] = mapped_column(Uuid, ForeignKey("aula.id"), nullable=True)
    removida_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    __table_args__ = (
        Index("ix_atividade_aula_id", "aula_id"),
        CheckConstraint(
            "(missao_id IS NULL) != (poder_id IS NULL)",
            name="ck_atividade_missao_id_ou_poder_id",
        ),
    )
