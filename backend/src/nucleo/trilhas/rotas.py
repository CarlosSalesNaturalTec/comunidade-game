import uuid
from dataclasses import asdict
from datetime import date, datetime
from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from ..armazenamento.fabrica import dependencia_de_armazenamento
from ..armazenamento.porta import PortaDeArmazenamento
from ..autenticacao import ContextoDaSessao, exigir_persona
from ..banco import obter_sessao
from ..bibliografias.modelo import BibliografiaDaMissao
from ..bibliografias.regra import consultar_bibliografia_da_missao, ler_disponibilidade_e_credito
from ..coletas.modelo import DesafioDeColeta
from ..configuracao import Configuracao, obter_configuracao
from ..conteudos.modelo import ConteudoDaMissao
from ..conteudos.regra import consultar_conteudos_da_missao
from ..conteudos.rotas import ConteudoSaida, saida_do_conteudo
from ..criacoes_originais.modelo import TipoDeProducaoDaCriacaoOriginal
from ..culminancias.modelo import Culminancia
from ..culminancias.rotas import CulminanciaSaida, saida_da_culminancia
from ..desafios_extras.modelo import DesafioExtra
from ..desafios_extras.regra import desafios_extras_elegiveis_do_guerreiro
from ..desafios_extras.regra import quantidade_restante as calcular_quantidade_restante_do_extra
from ..equipes.modelo import Equipe
from ..erros import NaoEncontrado, PermissaoNegada
from ..ods.modelo import EtiquetaOds
from ..ods.regra import cobertura_por_trilha
from ..ods.rotas import EtiquetaOdsSaida, saida_da_etiqueta
from ..personas.modelo import Papel, Persona
from ..pontos_de_apoio.modelo import PontoDeApoio
from ..recompensas_de_marco.regra import entregar_na_aprovacao
from ..recursos.modelo import TipoDeRecurso
from ..tempo import agora
from .modelo import (
    LIMITE_DA_RESPOSTA_FALADA,
    Atividade,
    DesbloqueioDaMissao,
    EtapaDoCiclo,
    FormatoDeAtividade,
    Missao,
    ModalidadeDeAtividade,
    PerguntaDoDesbloqueio,
    SituacaoDaTrilha,
    TipoDeDesafioDeDesbloqueio,
    Trilha,
)
from .regra import (
    abrir_envio_da_comprovacao,
    abrir_envio_da_imagem_da_pergunta,
    acrescentar_pergunta_do_desbloqueio,
    atividade_do_pratico,
    atividade_vigente,
    confirmar_envio_da_comprovacao,
    confirmar_envio_da_imagem_da_pergunta,
    consultar_inscricoes_do_guerreiro,
    consultar_progresso,
    corrigir_atividade,
    corrigir_missao,
    corrigir_pergunta_do_desbloqueio,
    criar_atividade,
    criar_missao,
    criar_trilha,
    declaracoes_da_mesma_equipe,
    declarar_cadencia_de_retomada,
    declarar_desafio_de_desbloqueio,
    derivar_percurso,
    desafios_em_aberto_do_guerreiro,
    despublicar_trilha,
    duplicar_trilha,
    enunciado_do_pratico,
    excluir_missao,
    fatos_da_atividade,
    inscrever_na_trilha,
    julgar_desafio_pratico,
    kit_apresentado_da_missao,
    ler_arquivo_da_comprovacao,
    ler_imagem_da_pergunta,
    ler_situacao_do_pratico,
    listar_desbloqueios_praticos_pendentes,
    missao_vigente,
    missoes_desbloqueadas_pelo_guerreiro,
    mover_missao,
    obter_proxima_missao,
    perguntas_do_desbloqueio,
    perguntas_do_desbloqueio_por_missao,
    pratico_e_legado,
    pratico_em_equipe,
    publicar_trilha,
    remover_atividade,
    remover_pergunta_do_desbloqueio,
    retomadas_em_aberto_do_guerreiro,
    submeter_desafio_de_desbloqueio,
    submeter_pratico_da_equipe,
)

roteador = APIRouter()

# Conteúdo educacional aberto sob licença fixa, decidida no documento 03
# (Estado atual — código aberto e CC BY-SA): não é parâmetro de operação,
# então não entra em `Configuracao`.
LICENCA_DO_CONTEUDO = "CC BY-SA"


class AtividadeSaida(BaseModel):
    id: uuid.UUID
    missao_id: uuid.UUID
    titulo: str
    descricao: str | None
    modalidade: ModalidadeDeAtividade
    formato: FormatoDeAtividade
    natureza: str
    producao_esperada: str
    aula_id: uuid.UUID | None


def saida_da_atividade(atividade: Atividade) -> AtividadeSaida:
    return AtividadeSaida(
        id=atividade.id,
        missao_id=atividade.missao_id,
        titulo=atividade.titulo,
        descricao=atividade.descricao,
        modalidade=atividade.modalidade,
        formato=atividade.formato,
        natureza=atividade.natureza,
        producao_esperada=atividade.producao_esperada,
        aula_id=atividade.aula_id,
    )


class BibliografiaPublicaSaida(BaseModel):
    id: uuid.UUID
    missao_id: uuid.UUID
    titulo: str
    capitulo: str
    # Presente também na leitura do Mestre autor (`GET /v1/trilhas/minhas`),
    # para a tela decidir se mostra disponibilidade e crédito — sem ele, uma
    # entrada vinculada pareceria não ter exemplar algum (change
    # `2026-09-15-leitura-de-conteudo-e-bibliografia-pelo-mestre`).
    item_patrimonial_id: uuid.UUID | None
    disponivel: bool | None
    apoiador_nome: str | None


def saida_da_bibliografia_publica(
    sessao_bd: Session, bibliografia: BibliografiaDaMissao, *, ponto_de_apoio_id: uuid.UUID | None
) -> BibliografiaPublicaSaida:
    disponivel, apoiador = ler_disponibilidade_e_credito(
        sessao_bd, bibliografia, ponto_de_apoio_id=ponto_de_apoio_id
    )
    return BibliografiaPublicaSaida(
        id=bibliografia.id,
        missao_id=bibliografia.missao_id,
        titulo=bibliografia.titulo,
        capitulo=bibliografia.capitulo,
        item_patrimonial_id=bibliografia.item_patrimonial_id,
        disponivel=disponivel,
        apoiador_nome=apoiador.nome if apoiador is not None else None,
    )


class MissaoSaida(BaseModel):
    id: uuid.UUID
    trilha_id: uuid.UUID
    titulo: str
    posicao: int
    nivel_de_dificuldade: int
    obrigatoria: bool
    e_sondagem: bool
    etapa_do_ciclo: EtapaDoCiclo
    cadencia_de_retomada: list[int] | None
    materiais: list[str] = Field(default_factory=list)
    atividades: list[AtividadeSaida] = Field(default_factory=list)
    etiquetas_ods: list[EtiquetaOdsSaida] = Field(default_factory=list)
    conteudos: list[ConteudoSaida] = Field(default_factory=list)
    bibliografia: list[BibliografiaPublicaSaida] = Field(default_factory=list)


def _etiquetas_da_missao(sessao_bd: Session, missao: Missao) -> list[EtiquetaOds]:
    """As etiquetas **próprias** da missão: a leitura não cai para a da
    trilha: a precedência do `RF-01-45` resolve o vínculo, não a leitura da
    autoria (`RF-09-98`)."""
    return sessao_bd.query(EtiquetaOds).filter_by(missao_id=missao.id).all()


def _saida_da_missao(
    missao: Missao,
    *,
    atividades: list[Atividade] | None = None,
    etiquetas: list[EtiquetaOds] | None = None,
    conteudos: list[ConteudoDaMissao] | None = None,
    bibliografia: list[BibliografiaPublicaSaida] | None = None,
) -> MissaoSaida:
    return MissaoSaida(
        id=missao.id,
        trilha_id=missao.trilha_id,
        titulo=missao.titulo,
        posicao=missao.posicao,
        nivel_de_dificuldade=missao.nivel_de_dificuldade,
        obrigatoria=missao.obrigatoria,
        e_sondagem=missao.e_sondagem,
        etapa_do_ciclo=missao.etapa_do_ciclo,
        cadencia_de_retomada=missao.cadencia_de_retomada,
        materiais=list(missao.materiais or []),
        atividades=[saida_da_atividade(atividade) for atividade in (atividades or [])],
        etiquetas_ods=[saida_da_etiqueta(etiqueta) for etiqueta in (etiquetas or [])],
        conteudos=[saida_do_conteudo(conteudo) for conteudo in (conteudos or [])],
        bibliografia=bibliografia or [],
    )


class CoberturaOdsDaTrilhaSaida(BaseModel):
    objetivos: list[int]
    ciclo: str


class TrilhaSaida(BaseModel):
    id: uuid.UUID
    nome: str
    objetivo: str
    area_do_conhecimento: str
    poder_id: uuid.UUID
    situacao: SituacaoDaTrilha
    motivo_da_situacao: str | None
    etiquetas_ods: list[EtiquetaOdsSaida] = Field(default_factory=list)
    cobertura_ods: CoberturaOdsDaTrilhaSaida


def _saida_da_trilha(sessao_bd: Session, trilha: Trilha, *, ciclo: str) -> TrilhaSaida:
    """A trilha sai com as etiquetas declaradas nela e com a cobertura
    resultante — a união dos objetivos dela e das missões dela, agregada por
    trilha e nunca por Guerreiro(a) —, acompanhada do rótulo do ciclo
    (`RF-09-92`, `RF-09-94`, `RF-01-42`, `RN-01-24`, design — decisão 5)."""
    etiquetas = sessao_bd.query(EtiquetaOds).filter_by(trilha_id=trilha.id).all()
    return TrilhaSaida(
        id=trilha.id,
        nome=trilha.nome,
        objetivo=trilha.objetivo,
        area_do_conhecimento=trilha.area_do_conhecimento,
        poder_id=trilha.poder_id,
        situacao=trilha.situacao,
        motivo_da_situacao=trilha.motivo_da_situacao,
        etiquetas_ods=[saida_da_etiqueta(etiqueta) for etiqueta in etiquetas],
        cobertura_ods=CoberturaOdsDaTrilhaSaida(
            objetivos=sorted(cobertura_por_trilha(sessao_bd, trilha.id)),
            ciclo=ciclo,
        ),
    )


class TrilhaComMissoesSaida(TrilhaSaida):
    missoes: list[MissaoSaida] = Field(default_factory=list)


def _saida_da_trilha_com_missoes(
    sessao_bd: Session, trilha: Trilha, *, missoes: list[MissaoSaida], ciclo: str
) -> TrilhaComMissoesSaida:
    return TrilhaComMissoesSaida(
        **_saida_da_trilha(sessao_bd, trilha, ciclo=ciclo).model_dump(), missoes=missoes
    )


class DesafioDeColetaDaMissaoSaida(BaseModel):
    id: uuid.UUID
    tipo_de_coleta_id: uuid.UUID
    cadencia: str
    vigencia_inicio: datetime
    vigencia_fim: datetime
    granularidade_exigida: str
    registros_que_pontuam_por_periodo: int


def _desafios_de_coleta_da_missao(
    sessao_bd: Session, missao: Missao
) -> list[DesafioDeColetaDaMissaoSaida]:
    """Só para `GET /v1/trilhas/minhas`: a leitura do Mestre autor, inclusive
    em rascunho — a mesma trilha própria em que atividades e etiquetas ODS já
    vêm aninhadas (`RF-09-27`, `RF-09-28`, `RF-09-04`, design — decisão 1)."""
    desafios = sessao_bd.query(DesafioDeColeta).filter_by(missao_id=missao.id).all()
    return [
        DesafioDeColetaDaMissaoSaida(
            id=desafio.id,
            tipo_de_coleta_id=desafio.tipo_de_coleta_id,
            cadencia=desafio.cadencia.value,
            vigencia_inicio=desafio.vigencia_inicio,
            vigencia_fim=desafio.vigencia_fim,
            granularidade_exigida=desafio.granularidade_exigida.value,
            registros_que_pontuam_por_periodo=desafio.registros_que_pontuam_por_periodo,
        )
        for desafio in desafios
    ]


class PerguntaDoDesbloqueioSaida(BaseModel):
    """A pergunta como o Guerreiro(a) a vê: **sem** a alternativa correta,
    que nunca sai do núcleo para ele (`RF-09-118`, design — decisão 6).
    `imagem_referencia` diz apenas **se** a pergunta tem imagem — os bytes
    vêm da rota própria, que confere quem pede (`RF-09-119`)."""

    id: uuid.UUID
    ordem: int
    enunciado: str
    alternativas: list[str]
    imagem_referencia: str | None = None


class PerguntaDaSondagemSaida(PerguntaDoDesbloqueioSaida):
    """A pergunta da **sondagem** no percurso do Guerreiro(a), com a
    alternativa correta: é dela que a tela tira o retorno de acerto ou de erro
    de cada resposta. Só a sondagem, que não tranca nada — a do desafio de
    desbloqueio segue só no núcleo (`RN-05-57`, `RF-05-99`)."""

    alternativa_correta: int


class PerguntaDoDesbloqueioAoAutorSaida(PerguntaDoDesbloqueioSaida):
    """Só ao Mestre autor, e só nesta rota: a pergunta com a alternativa
    correta."""

    alternativa_correta: int


def _saida_das_perguntas(
    perguntas: list[PerguntaDoDesbloqueio],
) -> list[PerguntaDoDesbloqueioSaida]:
    return [
        PerguntaDoDesbloqueioSaida(
            id=pergunta.id,
            ordem=pergunta.ordem,
            enunciado=pergunta.enunciado,
            alternativas=[
                pergunta.alternativa_1,
                pergunta.alternativa_2,
                pergunta.alternativa_3,
                pergunta.alternativa_4,
            ],
            imagem_referencia=pergunta.imagem_referencia,
        )
        for pergunta in perguntas
    ]


def _saida_das_perguntas_ao_autor(
    perguntas: list[PerguntaDoDesbloqueio],
) -> list[PerguntaDoDesbloqueioAoAutorSaida]:
    """A mesma pergunta, com a alternativa correta: só ao Mestre autor. A
    declaração e a leitura das trilhas próprias usam esta forma única, para
    que a App 09 alimente o mesmo formulário com as duas (design —
    decisão 2)."""
    return [
        PerguntaDoDesbloqueioAoAutorSaida(
            **saida.model_dump(), alternativa_correta=pergunta.alternativa_correta
        )
        for saida, pergunta in zip(_saida_das_perguntas(perguntas), perguntas, strict=True)
    ]


class KitApresentadoSaida(BaseModel):
    """O kit que o prático apresenta: a recompensa de marco e o nome do tipo
    de recurso dela (`RF-09-141`)."""

    recompensa_de_marco_id: uuid.UUID
    tipo_de_recurso_nome: str


def _saida_do_kit(sessao: Session, missao: Missao) -> KitApresentadoSaida | None:
    kit = kit_apresentado_da_missao(sessao, missao)
    if kit is None:
        return None
    return KitApresentadoSaida(
        recompensa_de_marco_id=kit.recompensa_de_marco_id,
        tipo_de_recurso_nome=kit.tipo_de_recurso_nome,
    )


class MissaoDoMestreSaida(MissaoSaida):
    """Só a saída de `GET /v1/trilhas/minhas` traz o desafio de coleta e o
    desafio de desbloqueio aninhados — a trilha pública e as demais rotas de
    missão continuam em `MissaoSaida` (design — decisão 1).

    O desafio de desbloqueio vem aqui com a **alternativa correta** e a
    referência da imagem de cada pergunta porque esta rota é exclusiva do
    Mestre autor: é ela que lhe permite reabrir e corrigir o que declarou,
    sem reenviar arquivo nem reescrever o quiz (`RF-09-26`, `RF-09-118`,
    `RF-09-119`). `tipo_do_desafio_de_desbloqueio` nulo é missão **sem**
    desafio declarado."""

    desafios_de_coleta: list[DesafioDeColetaDaMissaoSaida] = Field(default_factory=list)
    tipo_do_desafio_de_desbloqueio: TipoDeDesafioDeDesbloqueio | None = None
    desafio_de_desbloqueio_enunciado: str | None = None
    perguntas_do_desbloqueio: list[PerguntaDoDesbloqueioAoAutorSaida] = Field(default_factory=list)
    # Os três do prático vêm junto do enunciado: campo gravado e não
    # devolvido é formulário que renasce vazio (`RF-09-129` a `RF-09-131`,
    # design — decisão 6).
    desafio_pratico_forma_de_comprovacao: TipoDeProducaoDaCriacaoOriginal | None = None
    desafio_pratico_criterio_de_aceite: str | None = None
    desafio_pratico_titulo_curto: str | None = None
    desafio_pratico_kit_apresentado: KitApresentadoSaida | None = None
    # A atividade marcada como prático; nula no prático legado, que a tela
    # sinaliza para o Mestre marcar (`RF-09-155`, `RN-09-69`).
    desafio_pratico_atividade_id: uuid.UUID | None = None


class TrilhaDoMestreSaida(TrilhaSaida):
    """A leitura do Mestre autor traz também a **culminância** declarada da
    trilha — `None` é "esta trilha não tem culminância", dito e não suposto.
    Sem ela, o autor reabria a trilha e a aplicação afirmava que nunca houve
    culminância, oferecendo declarar de novo sobre um formulário vazio: a
    segunda declaração substitui a primeira e o critério de validação já
    escrito se perdia (`RF-09-29`, `RF-09-30`, `RF-09-06`)."""

    missoes: list[MissaoDoMestreSaida] = Field(default_factory=list)
    culminancia: CulminanciaSaida | None = None


def _obter_trilha(sessao_bd: Session, id_da_trilha: uuid.UUID) -> Trilha:
    trilha = sessao_bd.get(Trilha, id_da_trilha)
    if trilha is None:
        raise NaoEncontrado(mensagem="Trilha não encontrada.")
    return trilha


def _obter_missao(sessao_bd: Session, id_da_missao: uuid.UUID, *, vigente: bool = True) -> Missao:
    """A escrita de autoria trata a missão carimbada como inexistente (404,
    design — decisão 6); o fato novo do Guerreiro(a) pede `vigente=False` e
    recebe o 422 da regra (`conferir_missao_vigente`)."""
    missao = sessao_bd.get(Missao, id_da_missao)
    if missao is None or (vigente and missao.removida_em is not None):
        raise NaoEncontrado(mensagem="Missão não encontrada.")
    return missao


class CriarTrilhaEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    nome: str
    objetivo: str
    area_do_conhecimento: str
    poder_id: uuid.UUID | None = None


@roteador.post("/trilhas", status_code=201)
def criar_trilha_rota(
    entrada: CriarTrilhaEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    configuracao: Annotated[Configuracao, Depends(obter_configuracao)],
) -> TrilhaSaida:
    """`RF-09-01`: nasce em rascunho, com o Mestre em sessão como autor — a
    recusa a poder fora da natureza de Guerreiro(a) já é de `criar_trilha`,
    que a porta apenas reexpõe (design — decisão 1)."""
    autor = sessao_bd.get(Persona, contexto.persona_id)
    trilha = criar_trilha(
        sessao_bd,
        autor=autor,
        nome=entrada.nome,
        objetivo=entrada.objetivo,
        area_do_conhecimento=entrada.area_do_conhecimento,
        poder_id=entrada.poder_id,
    )
    sessao_bd.commit()
    return _saida_da_trilha(sessao_bd, trilha, ciclo=configuracao.ciclo_rotulo)


@roteador.post("/trilhas/{id_da_trilha}/duplicacao", status_code=201)
def duplicar_trilha_rota(
    id_da_trilha: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    configuracao: Annotated[Configuracao, Depends(obter_configuracao)],
) -> TrilhaSaida:
    """`RF-09-13`: o Mestre duplica uma trilha do catálogo como ponto de
    partida de outra, em rascunho e sob a própria autoria — a recusa de
    rascunho alheio e de quem não é Mestre já são de `duplicar_trilha`."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    trilha_de_origem = sessao_bd.get(Trilha, id_da_trilha)
    copia = duplicar_trilha(sessao_bd, trilha_de_origem, operador=operador)
    sessao_bd.commit()
    return _saida_da_trilha(sessao_bd, copia, ciclo=configuracao.ciclo_rotulo)


@roteador.get("/trilhas/minhas")
def listar_minhas_trilhas_rota(
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    configuracao: Annotated[Configuracao, Depends(obter_configuracao)],
) -> list[TrilhaDoMestreSaida]:
    """`RF-09-04`: as trilhas de que a persona em sessão é autora, rascunho
    incluso, com as missões na ordem da posição e as atividades de cada
    missão aninhadas na mesma resposta — o PRD-09 §9 não declara rota
    própria para nenhuma das duas (design — decisão 2). Bem comum da
    plataforma: sem filtro de comunidade (`RN-01-42`). Cada missão traz
    também os desafios de coleta já declarados nela (`RF-09-27`, `RF-09-28`,
    design — decisão 1), o **desafio de desbloqueio**, com a alternativa
    correta e a referência da imagem de cada pergunta (`RF-09-26`,
    `RF-09-118`, `RF-09-119`), e o **conteúdo** e a **bibliografia** já
    gravados, na mesma forma que a leitura pública já traz — é por esta
    leitura que o Mestre autor reabre e corrige o que declarou (`RF-09-14`,
    `RF-09-15`, `RF-09-21` a `RF-09-23`). A bibliografia sai sem
    `ponto_de_apoio_id`, porque o Mestre autor não lê como um Guerreiro(a)
    de um ponto específico: a disponibilidade fica indeterminada, e o
    crédito ao Apoiador continua resolvido quando existe aporte de origem
    (change `2026-09-15-leitura-de-conteudo-e-bibliografia-pelo-mestre`,
    design — decisão 2).

    Cada trilha traz ainda a **culminância** declarada, `None` quando não
    há — é por esta leitura que o Mestre autor a reabre e a corrige sem
    redigitá-la, e dela que a aplicação tira o que falta para publicar
    (`RF-09-29`, `RF-09-30`, `RF-09-06`)."""
    persona = sessao_bd.get(Persona, contexto.persona_id)
    trilhas = sessao_bd.query(Trilha).filter_by(autor_id=persona.id).all()

    saida = []
    for trilha in trilhas:
        missoes = (
            missao_vigente(sessao_bd.query(Missao).filter_by(trilha_id=trilha.id))
            .order_by(Missao.posicao)
            .all()
        )
        perguntas_por_missao = perguntas_do_desbloqueio_por_missao(
            sessao_bd, missao_ids=[missao.id for missao in missoes]
        )
        missoes_saida = []
        for missao in missoes:
            atividades = atividade_vigente(
                sessao_bd.query(Atividade).filter_by(missao_id=missao.id)
            ).all()
            bibliografias = consultar_bibliografia_da_missao(sessao_bd, missao.id)
            missoes_saida.append(
                MissaoDoMestreSaida(
                    **_saida_da_missao(
                        missao,
                        atividades=atividades,
                        etiquetas=_etiquetas_da_missao(sessao_bd, missao),
                        conteudos=consultar_conteudos_da_missao(sessao_bd, missao.id),
                        bibliografia=[
                            saida_da_bibliografia_publica(
                                sessao_bd, bibliografia, ponto_de_apoio_id=None
                            )
                            for bibliografia in bibliografias
                        ],
                    ).model_dump(),
                    desafios_de_coleta=_desafios_de_coleta_da_missao(sessao_bd, missao),
                    tipo_do_desafio_de_desbloqueio=missao.tipo_do_desafio_de_desbloqueio,
                    desafio_de_desbloqueio_enunciado=enunciado_do_pratico(sessao_bd, missao),
                    desafio_pratico_atividade_id=missao.atividade_do_pratico_id,
                    desafio_pratico_forma_de_comprovacao=(
                        missao.desafio_pratico_forma_de_comprovacao
                    ),
                    desafio_pratico_criterio_de_aceite=missao.desafio_pratico_criterio_de_aceite,
                    desafio_pratico_titulo_curto=missao.desafio_pratico_titulo_curto,
                    desafio_pratico_kit_apresentado=_saida_do_kit(sessao_bd, missao),
                    perguntas_do_desbloqueio=_saida_das_perguntas_ao_autor(
                        perguntas_por_missao.get(missao.id, [])
                    ),
                )
            )
        culminancia = sessao_bd.query(Culminancia).filter_by(trilha_id=trilha.id).first()
        saida.append(
            TrilhaDoMestreSaida(
                **_saida_da_trilha(sessao_bd, trilha, ciclo=configuracao.ciclo_rotulo).model_dump(),
                missoes=missoes_saida,
                culminancia=(
                    saida_da_culminancia(culminancia) if culminancia is not None else None
                ),
            )
        )
    return saida


class CriarMissaoEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    titulo: str | None = None
    posicao: int
    nivel_de_dificuldade: int
    obrigatoria: bool | None = None
    etapa_do_ciclo: str | None = None
    e_sondagem: bool = False
    materiais: list[str] | None = None


@roteador.post("/trilhas/{id_da_trilha}/missoes", status_code=201)
def criar_missao_rota(
    id_da_trilha: uuid.UUID,
    entrada: CriarMissaoEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> MissaoSaida:
    """`RF-09-02`, `RF-09-03`, `RF-09-80`, `RF-09-81`: a posse do Mestre
    autor e as recusas de título, obrigatoriedade, etapa e sondagem já são
    de `criar_missao` (design — decisão 1)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    trilha = _obter_trilha(sessao_bd, id_da_trilha)
    missao = criar_missao(
        sessao_bd,
        operador=operador,
        trilha=trilha,
        titulo=entrada.titulo,
        posicao=entrada.posicao,
        nivel_de_dificuldade=entrada.nivel_de_dificuldade,
        obrigatoria=entrada.obrigatoria,
        etapa_do_ciclo=entrada.etapa_do_ciclo,
        e_sondagem=entrada.e_sondagem,
        materiais=entrada.materiais,
    )
    sessao_bd.commit()
    return _saida_da_missao(missao, etiquetas=_etiquetas_da_missao(sessao_bd, missao))


class CorrigirMissaoEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    titulo: str | None = None
    nivel_de_dificuldade: int | None = None
    obrigatoria: bool | None = None
    etapa_do_ciclo: str | None = None
    e_sondagem: bool | None = None
    materiais: list[str] | None = None
    """Seis campos, todos opcionais: o que não vier conserva o valor gravado;
    `materiais` substitui a lista inteira, e lista vazia a apaga (`RF-09-140`).
    Não há `posicao` — com o `extra="forbid"`, mandá-la responde **422** pelo
    próprio contrato; a posição muda só pela ordem (design — decisão 2)."""


class CorrecaoDaMissaoSaida(BaseModel):
    missao: MissaoSaida
    situacao_da_trilha: SituacaoDaTrilha
    motivo_da_situacao: str | None


@roteador.patch("/missoes/{id_da_missao}")
def corrigir_missao_rota(
    id_da_missao: uuid.UUID,
    entrada: CorrigirMissaoEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> CorrecaoDaMissaoSaida:
    """`RF-09-136`, `RN-09-56`, `RN-09-59`: a autoria estrita, as recusas e a
    despublicação pela sondagem desmarcada são de `corrigir_missao`. A
    resposta traz a situação da trilha, para a tela saber se ela saiu do ar
    (design — decisão 7)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    missao = corrigir_missao(
        sessao_bd,
        operador=operador,
        missao=sessao_bd.get(Missao, id_da_missao),
        campos=entrada.model_dump(exclude_unset=True),
    )
    trilha = sessao_bd.get(Trilha, missao.trilha_id)
    sessao_bd.commit()
    return CorrecaoDaMissaoSaida(
        missao=_saida_da_missao(missao, etiquetas=_etiquetas_da_missao(sessao_bd, missao)),
        situacao_da_trilha=trilha.situacao,
        motivo_da_situacao=trilha.motivo_da_situacao,
    )


class MoverMissaoEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    direcao: str


class MovimentoDaMissaoSaida(BaseModel):
    missoes: list[MissaoSaida]


@roteador.post("/missoes/{id_da_missao}/ordem")
def mover_missao_rota(
    id_da_missao: uuid.UUID,
    entrada: MoverMissaoEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> MovimentoDaMissaoSaida:
    """`RF-09-137`, `RN-09-57`: troca a posição com a vizinha e devolve as
    duas missões que trocaram (design — decisões 3 a 5 e 7)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    trocadas = mover_missao(
        sessao_bd,
        operador=operador,
        missao=sessao_bd.get(Missao, id_da_missao),
        direcao=entrada.direcao,
    )
    sessao_bd.commit()
    return MovimentoDaMissaoSaida(
        missoes=[
            _saida_da_missao(missao, etiquetas=_etiquetas_da_missao(sessao_bd, missao))
            for missao in trocadas
        ]
    )


class ExclusaoDaMissaoSaida(BaseModel):
    missoes: list[MissaoSaida]
    situacao_da_trilha: SituacaoDaTrilha
    motivo_da_situacao: str | None


@roteador.delete("/missoes/{id_da_missao}")
def excluir_missao_rota(
    id_da_missao: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> ExclusaoDaMissaoSaida:
    """`RF-09-138`, `RN-09-56`, `RN-09-58`, `RN-09-59`: carimba a missão e as
    atividades dela, sobe as seguintes e, se quebrar trava de trilha
    publicada, a despublica. Devolve as missões que subiram, sem aninhados, e
    a situação da trilha (design — decisão 5)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    missao = sessao_bd.get(Missao, id_da_missao)
    subidas = excluir_missao(sessao_bd, operador=operador, missao=missao)
    trilha = sessao_bd.get(Trilha, missao.trilha_id)
    sessao_bd.commit()
    return ExclusaoDaMissaoSaida(
        missoes=[
            _saida_da_missao(subida, etiquetas=_etiquetas_da_missao(sessao_bd, subida))
            for subida in subidas
        ],
        situacao_da_trilha=trilha.situacao,
        motivo_da_situacao=trilha.motivo_da_situacao,
    )


class CriarAtividadeEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    titulo: str | None = None
    descricao: str | None = None
    modalidade: str | None = None
    formato: str | None = None
    natureza: str | None = None
    producao_esperada: str | None = None
    aula_id: uuid.UUID | None = None


@roteador.post("/missoes/{id_da_missao}/atividades", status_code=201)
def criar_atividade_rota(
    id_da_missao: uuid.UUID,
    entrada: CriarAtividadeEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> AtividadeSaida:
    """`RF-09-69`, `RF-09-70`, `RF-09-73`: a posse do Mestre autor da
    trilha, as recusas de título, modalidade e formato, e as do vínculo com
    a aula do encontro já são de `criar_atividade` (design — decisão 1)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    missao = _obter_missao(sessao_bd, id_da_missao)
    atividade = criar_atividade(
        sessao_bd,
        operador=operador,
        missao=missao,
        titulo=entrada.titulo,
        descricao=entrada.descricao,
        modalidade=entrada.modalidade,
        formato=entrada.formato,
        natureza=entrada.natureza,
        producao_esperada=entrada.producao_esperada,
        aula_id=entrada.aula_id,
    )
    sessao_bd.commit()
    return saida_da_atividade(atividade)


class CorrigirAtividadeEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    titulo: str | None = None
    descricao: str | None = None
    modalidade: str | None = None
    formato: str | None = None
    producao_esperada: str | None = None
    """Cinco campos, todos opcionais: o que não vier conserva o valor gravado.
    Não há `natureza` nem `aula_id` — com o `extra="forbid"` acima, mandar um
    deles responde **422** pelo próprio contrato (`RN-09-48`, `RN-09-49`)."""


@roteador.patch("/atividades/{id_da_atividade}")
def corrigir_atividade_rota(
    id_da_atividade: uuid.UUID,
    entrada: CorrigirAtividadeEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> AtividadeSaida:
    """`RF-09-127`: a autoria estrita, a recusa da avulsa e da carimbada, as
    conferências de campo e a limpeza da aula são de `corrigir_atividade`. O
    corpo vai como dicionário do que foi **declarado** — é o que distingue
    campo omitido de campo esvaziado (design — decisão 4)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    atividade = corrigir_atividade(
        sessao_bd,
        operador=operador,
        atividade=sessao_bd.get(Atividade, id_da_atividade),
        campos=entrada.model_dump(exclude_unset=True),
    )
    sessao_bd.commit()
    return saida_da_atividade(atividade)


@roteador.delete("/atividades/{id_da_atividade}", status_code=204)
def remover_atividade_rota(
    id_da_atividade: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> None:
    """`RF-09-128`, `RN-09-47`: carimba a atividade, zera a escolha corrente
    das equipes e recusa com 422 enquanto houver partida aberta — tudo de
    `remover_atividade`. Devolve 204: a atividade sai da leitura, e não há
    corpo que faça sentido devolver."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    remover_atividade(
        sessao_bd,
        operador=operador,
        atividade=sessao_bd.get(Atividade, id_da_atividade),
    )
    sessao_bd.commit()


class FatosDaAtividadeSaida(BaseModel):
    resultados: int
    producoes: int
    partidas_de_quiz: int
    partidas_abertas: int
    ocorrencias_de_conduta: int
    equipes_com_ela_corrente: int


@roteador.get("/atividades/{id_da_atividade}/fatos")
def fatos_da_atividade_rota(
    id_da_atividade: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> FatosDaAtividadeSaida:
    """`RF-09-128`: o que a tela diz ao Mestre antes de ele confirmar a
    remoção. Leitura própria, sob demanda — nunca aninhada na leitura das
    trilhas do Mestre (`RN-09-46`, design — decisão 7)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    fatos = fatos_da_atividade(
        sessao_bd,
        operador=operador,
        atividade=sessao_bd.get(Atividade, id_da_atividade),
    )
    return FatosDaAtividadeSaida(**asdict(fatos))


class DeclararCadenciaDeRetomadaEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    cadencia_de_retomada: list[int] | None = None


@roteador.post("/missoes/{id_da_missao}/retomada")
def declarar_cadencia_de_retomada_rota(
    id_da_missao: uuid.UUID,
    entrada: DeclararCadenciaDeRetomadaEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> MissaoSaida:
    """`RF-09-83`, `RF-09-101`: a cadência é sempre a que o Mestre autor
    declara; declarar de novo substitui a anterior, e `null` deixa a missão
    sem retomada (design — decisão 4)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    missao = _obter_missao(sessao_bd, id_da_missao)
    missao = declarar_cadencia_de_retomada(
        sessao_bd,
        operador=operador,
        missao=missao,
        cadencia_de_retomada=entrada.cadencia_de_retomada,
    )
    sessao_bd.commit()
    return _saida_da_missao(missao, etiquetas=_etiquetas_da_missao(sessao_bd, missao))


@roteador.post("/trilhas/{id_da_trilha}/publicacao")
def publicar_trilha_rota(
    id_da_trilha: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    configuracao: Annotated[Configuracao, Depends(obter_configuracao)],
) -> TrilhaSaida:
    """`RF-09-05` a `RF-09-09`, `RF-09-82`: publica ou republica a pedido do
    Mestre autor, sem aprovação — a posse estrita, as três travas e a
    recusa nomeando todas as pendentes já são de `publicar_trilha` (design —
    decisões 4, 5, 6, 7)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    trilha = sessao_bd.get(Trilha, id_da_trilha)
    trilha = publicar_trilha(sessao_bd, trilha, operador=operador)
    sessao_bd.commit()
    return _saida_da_trilha(sessao_bd, trilha, ciclo=configuracao.ciclo_rotulo)


class DespublicarTrilhaEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    motivo: str = Field(min_length=1)


@roteador.post("/trilhas/{id_da_trilha}/despublicacao")
def despublicar_trilha_rota(
    id_da_trilha: uuid.UUID,
    entrada: DespublicarTrilhaEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    configuracao: Annotated[Configuracao, Depends(obter_configuracao)],
) -> TrilhaSaida:
    """`RF-09-10`, `RF-09-11`: só Admin, sempre com motivo — a recusa de
    Mestre e a exigência do motivo já são de `despublicar_trilha`."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    trilha = sessao_bd.get(Trilha, id_da_trilha)
    trilha = despublicar_trilha(sessao_bd, trilha, operador=operador, motivo=entrada.motivo)
    sessao_bd.commit()
    return _saida_da_trilha(sessao_bd, trilha, ciclo=configuracao.ciclo_rotulo)


class TrilhaPublicaSaida(TrilhaComMissoesSaida):
    licenca: str
    autor_nome: str | None
    # `None` é "esta trilha ainda não declarou culminância" — a App 05
    # exibe isso em linguagem simples e não oferece a entrega da criação
    # original enquanto durar (`RF-05-39`).
    culminancia: CulminanciaSaida | None


@roteador.get("/trilhas/{id_da_trilha}")
def obter_trilha_publica_rota(
    id_da_trilha: uuid.UUID,
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    configuracao: Annotated[Configuracao, Depends(obter_configuracao)],
    ponto_de_apoio_id: uuid.UUID | None = None,
) -> TrilhaPublicaSaida:
    """`RF-09-09`, `RN-09-05`: pública, sem persona em sessão — só serve
    trilha publicada; rascunho e despublicada respondem como não
    encontrada, para não vazar a existência de rascunho alheio (`RF-09-04`,
    design — decisões 8). Destrava o consumo pela App 05 e pela App 01.

    `ponto_de_apoio_id` é opcional e só orienta a disponibilidade da
    bibliografia vinculada (`RF-09-22`): sem ele, a disponibilidade
    permanece indeterminada — nunca afirmada nem negada por suposição."""
    trilha = sessao_bd.get(Trilha, id_da_trilha)
    if trilha is None or trilha.situacao != SituacaoDaTrilha.publicada:
        raise NaoEncontrado(mensagem="Trilha não encontrada.")

    autor = sessao_bd.get(Persona, trilha.autor_id)
    missoes = (
        missao_vigente(sessao_bd.query(Missao).filter_by(trilha_id=trilha.id))
        .order_by(Missao.posicao)
        .all()
    )
    missoes_saida = []
    for missao in missoes:
        atividades = atividade_vigente(
            sessao_bd.query(Atividade).filter_by(missao_id=missao.id)
        ).all()
        bibliografias = consultar_bibliografia_da_missao(sessao_bd, missao.id)
        missoes_saida.append(
            _saida_da_missao(
                missao,
                atividades=atividades,
                etiquetas=_etiquetas_da_missao(sessao_bd, missao),
                conteudos=consultar_conteudos_da_missao(sessao_bd, missao.id),
                bibliografia=[
                    saida_da_bibliografia_publica(
                        sessao_bd, bibliografia, ponto_de_apoio_id=ponto_de_apoio_id
                    )
                    for bibliografia in bibliografias
                ],
            )
        )

    culminancia = sessao_bd.query(Culminancia).filter_by(trilha_id=trilha.id).first()

    return TrilhaPublicaSaida(
        **_saida_da_trilha_com_missoes(
            sessao_bd, trilha, missoes=missoes_saida, ciclo=configuracao.ciclo_rotulo
        ).model_dump(),
        licenca=LICENCA_DO_CONTEUDO,
        autor_nome=autor.nome if autor is not None else None,
        culminancia=saida_da_culminancia(culminancia) if culminancia is not None else None,
    )


def _exigir_guerreiro(contexto: ContextoDaSessao) -> None:
    if contexto.papel != Papel.guerreiro:
        raise PermissaoNegada(mensagem="Só o Guerreiro(a) executa esta operação.")


class InscricaoSaida(BaseModel):
    id: uuid.UUID
    trilha_id: uuid.UUID
    momento: str


@roteador.post("/eu/trilhas/{id_da_trilha}/inscricao", status_code=201)
def inscrever_na_trilha_rota(
    id_da_trilha: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> InscricaoSaida:
    """`RF-05-09`: ato do próprio Guerreiro(a) em sessão — a exigência de
    trilha publicada e a devolução da inscrição já existente são de
    `inscrever_na_trilha` (design — decisão 1)."""
    _exigir_guerreiro(contexto)
    guerreiro = sessao_bd.get(Persona, contexto.persona_id)
    trilha = sessao_bd.get(Trilha, id_da_trilha)
    inscricao = inscrever_na_trilha(sessao_bd, guerreiro=guerreiro, trilha=trilha)
    sessao_bd.commit()
    return InscricaoSaida(
        id=inscricao.id, trilha_id=inscricao.trilha_id, momento=inscricao.momento.isoformat()
    )


class TrilhaComProximaMissaoSaida(BaseModel):
    id: uuid.UUID
    nome: str
    poder_id: uuid.UUID
    proxima_missao_id: uuid.UUID | None
    proxima_missao_titulo: str | None
    proxima_missao_posicao: int | None


@roteador.get("/eu/trilhas")
def listar_minhas_trilhas_do_guerreiro_rota(
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> list[TrilhaComProximaMissaoSaida]:
    """`RF-05-08`, `RF-05-17`, `RN-05-21`: as trilhas em que o Guerreiro(a)
    em sessão está inscrito, cada uma com a próxima missão do percurso dele
    — nunca inscrição de terceiro, porque não há outro identificador senão
    o da própria sessão."""
    _exigir_guerreiro(contexto)
    saida = []
    for inscricao in consultar_inscricoes_do_guerreiro(sessao_bd, guerreiro_id=contexto.persona_id):
        trilha = sessao_bd.get(Trilha, inscricao.trilha_id)
        proxima = obter_proxima_missao(
            sessao_bd, guerreiro_id=contexto.persona_id, trilha_id=trilha.id
        )
        saida.append(
            TrilhaComProximaMissaoSaida(
                id=trilha.id,
                nome=trilha.nome,
                poder_id=trilha.poder_id,
                proxima_missao_id=proxima.id if proxima is not None else None,
                proxima_missao_titulo=proxima.titulo if proxima is not None else None,
                proxima_missao_posicao=proxima.posicao if proxima is not None else None,
            )
        )
    return saida


class DesafioDeDesbloqueioSaida(BaseModel):
    tipo: TipoDeDesafioDeDesbloqueio
    enunciado: str | None = None
    # Na sondagem, cada pergunta traz a alternativa correta; nas demais missões,
    # nunca (`RN-05-57`). A sondagem vem primeiro na união para a serialização
    # escolher a forma pelo tipo da instância.
    perguntas: list[PerguntaDaSondagemSaida] | list[PerguntaDoDesbloqueioSaida] | None = None
    # No prático, a forma aceita e o critério são o que o Guerreiro(a) precisa
    # para entregar; o título curto vem com eles, porque é do mesmo desafio
    # (`RF-09-129` a `RF-09-131`).
    forma_de_comprovacao: TipoDeProducaoDaCriacaoOriginal | None = None
    criterio_de_aceite: str | None = None
    titulo_curto: str | None = None
    kit_apresentado: KitApresentadoSaida | None = None
    # O prático em equipe se entrega pela equipe da aula, no caminho das
    # equipes, nunca pelo percurso individual (`RN-04-43`).
    em_equipe: bool = False


class ComprovacaoDoPraticoSaida(BaseModel):
    """O que ficou gravado da entrega, para a tela reencontrá-la sem segunda
    chamada: ao voltar à missão ela reapresenta o que foi entregue, em vez de
    um formulário vazio (`RF-05-93`)."""

    forma: TipoDeProducaoDaCriacaoOriginal | None = None
    comprovacao: str | None = None
    entrega_presencial: bool = False
    tem_arquivo: bool = False
    # O tipo real do arquivo enviado: é por ele que a bancada do Mestre decide
    # se exibe, se toca ou se oferece abrir — sem ele a tela teria de adivinhar
    # pela forma declarada, que não diz o formato (`RF-09-132`).
    tipo_do_arquivo: str | None = None


def _obter_desbloqueio_do_guerreiro(
    sessao_bd: Session, *, id_da_missao: uuid.UUID, guerreiro_id: uuid.UUID
) -> DesbloqueioDaMissao | None:
    return (
        sessao_bd.query(DesbloqueioDaMissao)
        .filter_by(missao_id=id_da_missao, guerreiro_id=guerreiro_id)
        .first()
    )


def _saida_da_comprovacao(
    missao: Missao, desbloqueio: DesbloqueioDaMissao | None
) -> ComprovacaoDoPraticoSaida | None:
    """`None` é "não há declaração de prático aqui" — dito e não suposto, como
    a leitura da culminância ensinou (`RF-05-93`)."""
    if desbloqueio is None:
        return None
    if missao.tipo_do_desafio_de_desbloqueio != TipoDeDesafioDeDesbloqueio.pratico:
        return None
    return ComprovacaoDoPraticoSaida(
        forma=missao.desafio_pratico_forma_de_comprovacao,
        comprovacao=desbloqueio.comprovacao,
        entrega_presencial=bool(desbloqueio.entrega_presencial),
        tem_arquivo=desbloqueio.comprovacao_referencia is not None,
        tipo_do_arquivo=desbloqueio.comprovacao_tipo_do_arquivo,
    )


class JulgamentoDoPraticoSaida(BaseModel):
    """O que o Mestre autor decidiu, servido a ele e ao próprio Guerreiro(a) —
    é dele que o motivo fala, e nada do julgamento fica gravado sem ser servido
    a ele (`RF-05-94`, `RF-09-133`, `RF-09-134`)."""

    cumpriu: bool
    publicavel: bool
    motivo: str | None = None
    julgado_em: str | None = None
    # As recompensas que a aprovação entregou no mesmo ato; vazia fora do
    # próprio julgamento (`RF-09-146`).
    recompensas_entregues: list[uuid.UUID] = Field(default_factory=list)


def _saida_do_julgamento(
    desbloqueio: DesbloqueioDaMissao | None,
) -> JulgamentoDoPraticoSaida | None:
    """`None` é "ainda não julgado" — dito e não suposto: o veredito em aberto
    é declaração aguardando o Mestre, nunca recusa (`RF-05-94`)."""
    if desbloqueio is None or desbloqueio.cumpriu is None:
        return None
    return JulgamentoDoPraticoSaida(
        cumpriu=desbloqueio.cumpriu,
        publicavel=bool(desbloqueio.publicavel),
        motivo=desbloqueio.motivo_do_julgamento,
        julgado_em=desbloqueio.julgado_em.isoformat()
        if desbloqueio.julgado_em is not None
        else None,
    )


class MissaoNoPercursoSaida(BaseModel):
    id: uuid.UUID
    titulo: str
    posicao: int
    obrigatoria: bool
    e_sondagem: bool
    desbloqueada: bool
    e_proxima: bool
    aguardando_mestre: bool
    motivo_do_bloqueio: str | None
    desafio_de_desbloqueio: DesafioDeDesbloqueioSaida | None
    # A entrega que o próprio Guerreiro(a) já fez: ao voltar à missão a tela
    # reapresenta o que ele entregou, em vez de um formulário vazio — a lição
    # das quatro linhas de conserto do bloco do PRD-09 (`RF-05-93`).
    comprovacao_entregue: ComprovacaoDoPraticoSaida | None = None
    # E o que o Mestre autor decidiu sobre ela: o motivo só serve se a criança
    # o ler, e gravá-lo sem servi-lo seria o defeito *write-only* que este
    # bloco já consertou quatro vezes (`RF-05-94`).
    julgamento: JulgamentoDoPraticoSaida | None = None


def _saida_do_desafio_de_desbloqueio(
    sessao: Session, missao: Missao
) -> DesafioDeDesbloqueioSaida | None:
    if missao.tipo_do_desafio_de_desbloqueio is None:
        return None
    perguntas = None
    if missao.tipo_do_desafio_de_desbloqueio == TipoDeDesafioDeDesbloqueio.quiz:
        do_desbloqueio = perguntas_do_desbloqueio(sessao, missao_id=missao.id)
        perguntas = _saida_das_perguntas(do_desbloqueio)
        if missao.e_sondagem:
            # O gabarito só da sondagem, para o retorno por pergunta (`RN-05-57`).
            perguntas = [
                PerguntaDaSondagemSaida(
                    **saida.model_dump(), alternativa_correta=pergunta.alternativa_correta
                )
                for saida, pergunta in zip(perguntas, do_desbloqueio, strict=True)
            ]
    return DesafioDeDesbloqueioSaida(
        tipo=missao.tipo_do_desafio_de_desbloqueio,
        enunciado=enunciado_do_pratico(sessao, missao),
        perguntas=perguntas,
        forma_de_comprovacao=missao.desafio_pratico_forma_de_comprovacao,
        criterio_de_aceite=missao.desafio_pratico_criterio_de_aceite,
        titulo_curto=missao.desafio_pratico_titulo_curto,
        kit_apresentado=_saida_do_kit(sessao, missao),
        em_equipe=pratico_em_equipe(sessao, missao),
    )


@roteador.get("/eu/trilhas/{id_da_trilha}/missoes/{ordem}")
def obter_missao_no_percurso_rota(
    id_da_trilha: uuid.UUID,
    ordem: int,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> MissaoNoPercursoSaida:
    """`RF-05-08`, `RF-05-10`, `RN-05-21`: o estado da missão no percurso do
    Guerreiro(a) em sessão — desbloqueada, próxima, bloqueada com motivo ou
    aguardando o Mestre. O conteúdo e a bibliografia continuam vindo de
    `GET /v1/trilhas/{id}` (design — decisão 6); `ordem` é a posição da
    missão na trilha."""
    _exigir_guerreiro(contexto)
    percurso = derivar_percurso(sessao_bd, guerreiro_id=contexto.persona_id, trilha_id=id_da_trilha)
    item = next((item for item in percurso if item.missao.posicao == ordem), None)
    if item is None:
        raise NaoEncontrado(mensagem="Missão não encontrada nesta posição da trilha.")
    desbloqueio_do_percurso = _obter_desbloqueio_do_guerreiro(
        sessao_bd, id_da_missao=item.missao.id, guerreiro_id=contexto.persona_id
    )
    return MissaoNoPercursoSaida(
        id=item.missao.id,
        titulo=item.missao.titulo,
        posicao=item.missao.posicao,
        obrigatoria=item.missao.obrigatoria,
        e_sondagem=item.missao.e_sondagem,
        desbloqueada=item.desbloqueada,
        e_proxima=item.e_proxima,
        aguardando_mestre=item.aguardando_mestre,
        motivo_do_bloqueio=item.motivo_do_bloqueio,
        desafio_de_desbloqueio=_saida_do_desafio_de_desbloqueio(sessao_bd, item.missao),
        comprovacao_entregue=_saida_da_comprovacao(item.missao, desbloqueio_do_percurso),
        julgamento=_saida_do_julgamento(desbloqueio_do_percurso),
    )


class PerguntaDoDesbloqueioEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    enunciado: str
    alternativas: list[str]
    alternativa_correta: int
    # A referência que volta conserva a imagem; omiti-la a remove. A
    # conferência contra as imagens daquela missão é da regra
    # (`RF-09-119`, design — decisão 3).
    imagem_referencia: str | None = None


class DeclararDesafioDeDesbloqueioEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    tipo: str
    # O quiz traz `perguntas`, uma ou mais; o prático traz a atividade
    # marcada, cujo título e descrição são o enunciado (`RF-09-118`,
    # `RF-09-155`). A recusa de cada caso é da regra, não do schema, para que
    # a mensagem chegue ao Mestre por campo.
    enunciado: str | None = None
    atividade_do_pratico_id: uuid.UUID | None = None
    perguntas: list[PerguntaDoDesbloqueioEntrada] | None = None
    # Só do prático, e anuláveis aqui de propósito: é a regra que exige os
    # três no prático e os recusa no quiz, com a mensagem por campo
    # (`RF-09-129` a `RF-09-131`, `RN-09-50`).
    forma_de_comprovacao: str | None = None
    criterio_de_aceite: str | None = None
    titulo_curto: str | None = None
    # Opcional, só do prático: a recompensa de marco da trilha que ele
    # apresenta como kit (`RF-09-141`).
    kit_apresentado_id: uuid.UUID | None = None


class MissaoComDesafioDeDesbloqueioSaida(MissaoSaida):
    """Só a resposta desta rota traz o desafio inteiro, alternativa correta
    inclusa — nunca `MissaoSaida` das rotas públicas ou de leitura geral,
    para que a resposta certa não vaze ao Guerreiro(a) (design — decisão 4).
    """

    tipo_do_desafio_de_desbloqueio: TipoDeDesafioDeDesbloqueio
    desafio_de_desbloqueio_enunciado: str | None
    perguntas_do_desbloqueio: list[PerguntaDoDesbloqueioAoAutorSaida]
    desafio_pratico_forma_de_comprovacao: TipoDeProducaoDaCriacaoOriginal | None = None
    desafio_pratico_criterio_de_aceite: str | None = None
    desafio_pratico_titulo_curto: str | None = None
    desafio_pratico_kit_apresentado: KitApresentadoSaida | None = None
    desafio_pratico_atividade_id: uuid.UUID | None = None


@roteador.post("/missoes/{id_da_missao}/desbloqueio")
def declarar_desafio_de_desbloqueio_rota(
    id_da_missao: uuid.UUID,
    entrada: DeclararDesafioDeDesbloqueioEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> MissaoComDesafioDeDesbloqueioSaida:
    """`RF-09-26`, `RF-09-117`: o Mestre autor declara o desafio de
    desbloqueio, na forma de quiz ou de desafio prático — a posse e as
    recusas de enunciado, alternativas e alternativa correta já são de
    `declarar_desafio_de_desbloqueio` (design — decisão 4). Só esta
    resposta, ao próprio Mestre autor, traz a alternativa correta."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    missao = _obter_missao(sessao_bd, id_da_missao)
    missao = declarar_desafio_de_desbloqueio(
        sessao_bd,
        operador=operador,
        missao=missao,
        tipo=entrada.tipo,
        enunciado=entrada.enunciado,
        perguntas=[pergunta.model_dump() for pergunta in entrada.perguntas]
        if entrada.perguntas is not None
        else None,
        forma_de_comprovacao=entrada.forma_de_comprovacao,
        criterio_de_aceite=entrada.criterio_de_aceite,
        titulo_curto=entrada.titulo_curto,
        kit_apresentado_id=entrada.kit_apresentado_id,
        atividade_do_pratico_id=entrada.atividade_do_pratico_id,
    )
    sessao_bd.commit()
    perguntas = perguntas_do_desbloqueio(sessao_bd, missao_id=missao.id)
    return MissaoComDesafioDeDesbloqueioSaida(
        **_saida_da_missao(missao, etiquetas=_etiquetas_da_missao(sessao_bd, missao)).model_dump(),
        tipo_do_desafio_de_desbloqueio=missao.tipo_do_desafio_de_desbloqueio,
        desafio_de_desbloqueio_enunciado=enunciado_do_pratico(sessao_bd, missao),
        desafio_pratico_atividade_id=missao.atividade_do_pratico_id,
        perguntas_do_desbloqueio=_saida_das_perguntas_ao_autor(perguntas),
        desafio_pratico_forma_de_comprovacao=missao.desafio_pratico_forma_de_comprovacao,
        desafio_pratico_criterio_de_aceite=missao.desafio_pratico_criterio_de_aceite,
        desafio_pratico_titulo_curto=missao.desafio_pratico_titulo_curto,
        desafio_pratico_kit_apresentado=_saida_do_kit(sessao_bd, missao),
    )


class PerguntaDoDesbloqueioEscritaEntrada(BaseModel):
    """A pergunta que o Mestre autor grava isoladamente. Sem
    `imagem_referencia`: a imagem daquela pergunta é das rotas de imagem,
    que a endereçam pelo id — corrigir o texto nunca mexe nela
    (`RF-09-120`, design — decisão 2)."""

    model_config = ConfigDict(extra="forbid")

    enunciado: str
    alternativas: list[str]
    alternativa_correta: int


@roteador.post("/missoes/{id_da_missao}/perguntas-do-desbloqueio", status_code=201)
def acrescentar_pergunta_do_desbloqueio_rota(
    id_da_missao: uuid.UUID,
    entrada: PerguntaDoDesbloqueioEscritaEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> PerguntaDoDesbloqueioAoAutorSaida:
    """`RF-09-120`, `RN-09-44`: acrescenta uma pergunta ao quiz sem tocar
    nas demais — a posse, a completude e a ordem já são de
    `acrescentar_pergunta_do_desbloqueio`. A resposta traz a alternativa
    correta e o id, que é o endereço da imagem daquela pergunta."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    missao = _obter_missao(sessao_bd, id_da_missao)
    pergunta = acrescentar_pergunta_do_desbloqueio(
        sessao_bd, operador=operador, missao=missao, pergunta=entrada.model_dump()
    )
    sessao_bd.commit()
    return _saida_das_perguntas_ao_autor([pergunta])[0]


@roteador.put("/perguntas-do-desbloqueio/{id_da_pergunta}")
def corrigir_pergunta_do_desbloqueio_rota(
    id_da_pergunta: uuid.UUID,
    entrada: PerguntaDoDesbloqueioEscritaEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> PerguntaDoDesbloqueioAoAutorSaida:
    """`RF-09-120`, `RN-09-44`, `RN-05-47`: corrige uma pergunta sem tocar
    nas demais. `PUT`, não `PATCH`, porque a pergunta só grava completa. A
    resposta devolve a pergunta **como ficou**, id inclusive: a correção de
    pergunta já respondida nasce em linha nova, e é por esta resposta que o
    cliente sabe o id que passou a valer (design — decisões 1 e 2)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    pergunta = corrigir_pergunta_do_desbloqueio(
        sessao_bd,
        operador=operador,
        pergunta=sessao_bd.get(PerguntaDoDesbloqueio, id_da_pergunta),
        conteudo=entrada.model_dump(),
    )
    sessao_bd.commit()
    return _saida_das_perguntas_ao_autor([pergunta])[0]


@roteador.delete("/perguntas-do-desbloqueio/{id_da_pergunta}", status_code=204)
def remover_pergunta_do_desbloqueio_rota(
    id_da_pergunta: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> Response:
    """`RF-09-120`, `RN-09-43`: tira uma pergunta do quiz. A recusa da
    remoção da única pergunta é de `remover_pergunta_do_desbloqueio`."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    remover_pergunta_do_desbloqueio(
        sessao_bd,
        operador=operador,
        pergunta=sessao_bd.get(PerguntaDoDesbloqueio, id_da_pergunta),
    )
    sessao_bd.commit()
    return Response(status_code=204)


def _obter_pergunta_do_desbloqueio(
    sessao_bd: Session, id_da_pergunta: uuid.UUID
) -> PerguntaDoDesbloqueio:
    pergunta = sessao_bd.get(PerguntaDoDesbloqueio, id_da_pergunta)
    if pergunta is None:
        raise NaoEncontrado(mensagem="Pergunta não encontrada.")
    return pergunta


class AbrirEnvioDaImagemEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    tipo_mime: str
    tamanho_declarado: int


class AbrirEnvioDaImagemSaida(BaseModel):
    endereco_da_sessao: str


@roteador.post("/perguntas-do-desbloqueio/{id_da_pergunta}/imagem", status_code=201)
def abrir_envio_da_imagem_da_pergunta_rota(
    id_da_pergunta: uuid.UUID,
    entrada: AbrirEnvioDaImagemEntrada,
    requisicao: Request,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    armazenamento: Annotated[PortaDeArmazenamento, Depends(dependencia_de_armazenamento)],
) -> AbrirEnvioDaImagemSaida:
    """`RF-09-119`, `RF-09-115`: abre a sessão retomável da imagem da
    pergunta — a autoria, os formatos e o teto de 1 MB já são de
    `abrir_envio_da_imagem_da_pergunta`. Os bytes nunca passam por aqui."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    pergunta = _obter_pergunta_do_desbloqueio(sessao_bd, id_da_pergunta)
    # A origem de quem vai enviar os bytes vai com a abertura da sessão: o
    # envio parte do navegador e o armazenamento é outra origem, que só o
    # aceita sabendo de onde vem (`RF-09-19`, design — decisão 3).
    endereco = abrir_envio_da_imagem_da_pergunta(
        sessao_bd,
        pergunta,
        operador=operador,
        tipo_mime=entrada.tipo_mime,
        tamanho_declarado=entrada.tamanho_declarado,
        armazenamento=armazenamento,
        origem=requisicao.headers.get("Origin"),
    )
    sessao_bd.commit()
    return AbrirEnvioDaImagemSaida(endereco_da_sessao=endereco)


@roteador.patch("/perguntas-do-desbloqueio/{id_da_pergunta}/imagem")
def confirmar_envio_da_imagem_da_pergunta_rota(
    id_da_pergunta: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    armazenamento: Annotated[PortaDeArmazenamento, Depends(dependencia_de_armazenamento)],
) -> PerguntaDoDesbloqueioSaida:
    """Confirma o envio encerrado pelo cliente — só agora a pergunta passa
    a ter imagem, depois de o armazenamento apurar o tamanho real
    (`RF-09-119`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    pergunta = _obter_pergunta_do_desbloqueio(sessao_bd, id_da_pergunta)
    pergunta = confirmar_envio_da_imagem_da_pergunta(
        sessao_bd, pergunta, operador=operador, armazenamento=armazenamento
    )
    sessao_bd.commit()
    return _saida_das_perguntas([pergunta])[0]


@roteador.get("/perguntas-do-desbloqueio/{id_da_pergunta}/imagem")
def ler_imagem_da_pergunta_rota(
    id_da_pergunta: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    armazenamento: Annotated[PortaDeArmazenamento, Depends(dependencia_de_armazenamento)],
) -> Response:
    """`RF-09-119`, `RF-05-89`: os bytes da imagem, ao Mestre autor da
    trilha e ao Guerreiro(a) inscrito nela — a autorização e o 404 da
    pergunta sem imagem são de `ler_imagem_da_pergunta` (design — decisão
    5)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    pergunta = _obter_pergunta_do_desbloqueio(sessao_bd, id_da_pergunta)
    imagem = ler_imagem_da_pergunta(
        sessao_bd, pergunta, operador=operador, armazenamento=armazenamento
    )
    return Response(content=imagem.bytes_da_imagem, media_type=imagem.tipo_mime)


class RespostaDoDesbloqueioEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    pergunta_id: uuid.UUID
    # Uma forma só: a alternativa, ou — na sondagem, e só nela — a
    # transcrição da fala que não se ligou a nenhuma (`RF-05-98`,
    # `RN-05-55`). A regra confere a forma e a missão.
    alternativa_escolhida: int | None = None
    resposta_falada: str | None = Field(default=None, max_length=LIMITE_DA_RESPOSTA_FALADA)


class SubmeterDesafioDeDesbloqueioEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # O quiz vai de uma vez, com a resposta de todas as perguntas
    # (`RF-05-89`); o prático traz a **comprovação** na forma que o Mestre
    # autor aceitou (`RF-05-91`), ou a escolha de entregá-la ao Mestre no
    # encontro (`RN-05-51`). Nas quatro formas de mídia o corpo não vem aqui:
    # a declaração nasce sem arquivo e o recebe pelas rotas de envio.
    respostas: list[RespostaDoDesbloqueioEntrada] | None = None
    comprovacao: str | None = None
    entrega_presencial: bool = False


class SubmeterDesafioDeDesbloqueioSaida(BaseModel):
    aprovado: bool | None
    aguardando_mestre: bool
    acertos: int
    total: int
    comprovacao_entregue: ComprovacaoDoPraticoSaida | None = None


@roteador.post("/eu/missoes/{id_da_missao}/desbloqueio", status_code=201)
def submeter_desafio_de_desbloqueio_rota(
    id_da_missao: uuid.UUID,
    entrada: SubmeterDesafioDeDesbloqueioEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> SubmeterDesafioDeDesbloqueioSaida:
    """`RF-05-13`, `RF-05-14`, `RN-05-06`, `RN-05-20`: o Guerreiro(a)
    inscrito submete o desafio — a aferição do quiz, a declaração do
    prático e a exigência de inscrição já são de
    `submeter_desafio_de_desbloqueio`."""
    _exigir_guerreiro(contexto)
    guerreiro = sessao_bd.get(Persona, contexto.persona_id)
    missao = _obter_missao(sessao_bd, id_da_missao, vigente=False)
    resultado = submeter_desafio_de_desbloqueio(
        sessao_bd,
        guerreiro=guerreiro,
        missao=missao,
        respostas=[resposta.model_dump() for resposta in entrada.respostas]
        if entrada.respostas is not None
        else None,
        comprovacao=entrada.comprovacao,
        entrega_presencial=entrada.entrega_presencial,
    )
    sessao_bd.commit()
    return SubmeterDesafioDeDesbloqueioSaida(
        aprovado=resultado.aprovado,
        aguardando_mestre=resultado.aprovado is None,
        acertos=resultado.acertos,
        total=resultado.total,
        comprovacao_entregue=_saida_da_comprovacao(missao, resultado.desbloqueio),
    )


class SubmeterPraticoDaEquipeEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    comprovacao: str | None = None
    entrega_presencial: bool = False


class SubmeterPraticoDaEquipeSaida(BaseModel):
    aguardando_mestre: bool
    # Quantos integrantes presentes a declaração alcançou (`RF-09-156`).
    integrantes_declarados: int
    comprovacao_entregue: ComprovacaoDoPraticoSaida | None = None


@roteador.post("/equipes/{id_da_equipe}/missoes/{id_da_missao}/desbloqueio", status_code=201)
def submeter_pratico_da_equipe_rota(
    id_da_equipe: uuid.UUID,
    id_da_missao: uuid.UUID,
    entrada: SubmeterPraticoDaEquipeEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> SubmeterPraticoDaEquipeSaida:
    """`RF-04-85`, `RN-04-43`, `RF-09-156`: a equipe da aula declara o
    prático em equipe uma vez, pelo aparelho dela, e a declaração vale para
    cada integrante presente. A mídia sobe pelas rotas de envio do próprio
    integrante que entrega e se propaga aos demais na confirmação."""
    _exigir_guerreiro(contexto)
    operador = sessao_bd.get(Persona, contexto.persona_id)
    equipe = sessao_bd.get(Equipe, id_da_equipe)
    missao = _obter_missao(sessao_bd, id_da_missao, vigente=False)
    declarados = submeter_pratico_da_equipe(
        sessao_bd,
        operador=operador,
        equipe=equipe,
        missao=missao,
        comprovacao=entrada.comprovacao,
        entrega_presencial=entrada.entrega_presencial,
    )
    sessao_bd.commit()
    do_operador = next(
        (linha for linha in declarados if linha.guerreiro_id == operador.id), declarados[0]
    )
    return SubmeterPraticoDaEquipeSaida(
        aguardando_mestre=True,
        integrantes_declarados=len(declarados),
        comprovacao_entregue=_saida_da_comprovacao(missao, do_operador),
    )


class AbrirEnvioDaComprovacaoEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    tipo_mime: str
    tamanho_declarado: int


class AbrirEnvioDaComprovacaoSaida(BaseModel):
    endereco_da_sessao: str


@roteador.post("/eu/missoes/{id_da_missao}/desbloqueio/comprovacao", status_code=201)
def abrir_envio_da_comprovacao_rota(
    id_da_missao: uuid.UUID,
    entrada: AbrirEnvioDaComprovacaoEntrada,
    requisicao: Request,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    armazenamento: Annotated[PortaDeArmazenamento, Depends(dependencia_de_armazenamento)],
) -> AbrirEnvioDaComprovacaoSaida:
    """`RF-05-91`: abre a sessão retomável da comprovação em mídia, no molde
    de `/criacoes/{id}/arquivo`. Quem envia, os formatos e o teto são de
    `abrir_envio_da_comprovacao`; os bytes nunca passam por aqui."""
    _exigir_guerreiro(contexto)
    operador = sessao_bd.get(Persona, contexto.persona_id)
    desbloqueio = _obter_desbloqueio_do_guerreiro(
        sessao_bd, id_da_missao=id_da_missao, guerreiro_id=contexto.persona_id
    )
    # A origem de quem vai enviar os bytes vai com a abertura da sessão: o
    # envio parte do navegador e o armazenamento é outra origem, que só o
    # aceita sabendo de onde vem (`RF-09-19`).
    endereco = abrir_envio_da_comprovacao(
        sessao_bd,
        desbloqueio,
        operador=operador,
        tipo_mime=entrada.tipo_mime,
        tamanho_declarado=entrada.tamanho_declarado,
        armazenamento=armazenamento,
        origem=requisicao.headers.get("Origin"),
    )
    sessao_bd.commit()
    return AbrirEnvioDaComprovacaoSaida(endereco_da_sessao=endereco)


@roteador.patch("/eu/missoes/{id_da_missao}/desbloqueio/comprovacao")
def confirmar_envio_da_comprovacao_rota(
    id_da_missao: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    armazenamento: Annotated[PortaDeArmazenamento, Depends(dependencia_de_armazenamento)],
) -> ComprovacaoDoPraticoSaida:
    """Confirma o envio encerrado pelo cliente — só agora a comprovação serve
    bytes, depois de o armazenamento apurar o tamanho real (`RF-05-91`)."""
    _exigir_guerreiro(contexto)
    operador = sessao_bd.get(Persona, contexto.persona_id)
    desbloqueio = _obter_desbloqueio_do_guerreiro(
        sessao_bd, id_da_missao=id_da_missao, guerreiro_id=contexto.persona_id
    )
    desbloqueio = confirmar_envio_da_comprovacao(
        sessao_bd, desbloqueio, operador=operador, armazenamento=armazenamento
    )
    sessao_bd.commit()
    missao = _obter_missao(sessao_bd, id_da_missao, vigente=False)
    return _saida_da_comprovacao(missao, desbloqueio)


@roteador.get("/missoes/{id_da_missao}/desbloqueios/{id_do_guerreiro}/comprovacao")
def ler_comprovacao_do_pratico_rota(
    id_da_missao: uuid.UUID,
    id_do_guerreiro: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    armazenamento: Annotated[PortaDeArmazenamento, Depends(dependencia_de_armazenamento)],
) -> Response:
    """`RF-05-93`: os bytes da comprovação, a quem a entregou e ao Mestre autor
    da trilha. A rota é a mesma forma do julgamento — por missão e Guerreiro(a)
    —, porque é por ela que a bancada do Mestre alcança a entrega. A
    autorização e o 404 sem mídia são de `ler_arquivo_da_comprovacao`."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    desbloqueio = _obter_desbloqueio_do_guerreiro(
        sessao_bd, id_da_missao=id_da_missao, guerreiro_id=id_do_guerreiro
    )
    arquivo = ler_arquivo_da_comprovacao(
        sessao_bd, desbloqueio, operador=operador, armazenamento=armazenamento
    )
    return Response(content=arquivo.bytes_do_arquivo, media_type=arquivo.tipo_mime)


class IntegranteDeclaradoSaida(BaseModel):
    guerreiro_id: uuid.UUID
    guerreiro_nome: str | None


class DesbloqueioPendenteSaida(BaseModel):
    id: uuid.UUID
    guerreiro_id: uuid.UUID
    guerreiro_nome: str | None
    missao_id: uuid.UUID
    missao_titulo: str
    momento: str
    # A entrega vem com a pendência: sem ela o Mestre julga às cegas, e
    # devolvê-la aqui é o que deixa a bancada pronta para a fatia 27
    # (`RF-05-93`). Os bytes ficam na rota própria — listagem não serve
    # arquivo.
    criterio_de_aceite: str | None = None
    comprovacao_entregue: ComprovacaoDoPraticoSaida | None = None
    # O prático é a atividade marcada: a bancada mostra qual, sinaliza o
    # legado sem marca e agrupa a declaração da equipe num item só, com os
    # integrantes declarados (`RF-09-156`, `RN-09-69`).
    atividade_titulo: str | None = None
    legado: bool = False
    equipe_id: uuid.UUID | None = None
    integrantes: list[IntegranteDeclaradoSaida] = []


@roteador.get("/missoes/desbloqueios-pendentes")
def listar_desbloqueios_pendentes_rota(
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> list[DesbloqueioPendenteSaida]:
    """`RF-09-117`: as declarações de desafio prático ainda não julgadas,
    só das trilhas do Mestre autor em sessão."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    pendentes = listar_desbloqueios_praticos_pendentes(sessao_bd, operador=operador)
    saida = []
    grupos: dict[tuple, DesbloqueioPendenteSaida] = {}
    for pendente in pendentes:
        guerreiro = sessao_bd.get(Persona, pendente.guerreiro_id)
        nome = guerreiro.nome if guerreiro is not None else None
        chave = (pendente.missao_id, pendente.equipe_id, pendente.aula_id)
        integrante = IntegranteDeclaradoSaida(
            guerreiro_id=pendente.guerreiro_id, guerreiro_nome=nome
        )
        if pendente.equipe_id is not None and chave in grupos:
            grupos[chave].integrantes.append(integrante)
            continue
        missao = sessao_bd.get(Missao, pendente.missao_id)
        atividade = atividade_do_pratico(sessao_bd, missao)
        item = DesbloqueioPendenteSaida(
            id=pendente.id,
            guerreiro_id=pendente.guerreiro_id,
            guerreiro_nome=nome,
            missao_id=pendente.missao_id,
            missao_titulo=missao.titulo,
            momento=pendente.momento.isoformat(),
            criterio_de_aceite=missao.desafio_pratico_criterio_de_aceite,
            comprovacao_entregue=_saida_da_comprovacao(missao, pendente),
            atividade_titulo=atividade.titulo if atividade is not None else None,
            legado=pratico_e_legado(missao),
            equipe_id=pendente.equipe_id,
            integrantes=[integrante],
        )
        if pendente.equipe_id is not None:
            grupos[chave] = item
        saida.append(item)
    return saida


class JulgarDesafioPraticoEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    # Os **dois vereditos** e o motivo, num ato só (`RF-09-133`, `RF-09-134`):
    # `cumpriu` abre a missão seguinte e grava o Resultado da atividade marcada
    # com o `desfecho` (`RN-09-68`), `publicavel` leva a entrega à vitrine, e o
    # motivo é exigido em todo veredito negativo (`RN-09-53`). O julgamento é
    # atômico — a recusa de um não grava o outro.
    cumpriu: bool
    publicavel: bool = False
    motivo: str | None = None
    desfecho: str | None = None


@roteador.post("/missoes/{id_da_missao}/desbloqueios/{id_do_guerreiro}/julgamento")
def julgar_desafio_pratico_rota(
    id_da_missao: uuid.UUID,
    id_do_guerreiro: uuid.UUID,
    entrada: JulgarDesafioPraticoEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> JulgamentoDoPraticoSaida:
    """`RF-09-117`, `RF-09-133`: o Mestre autor julga nos dois vereditos —
    cumprido, a declaração vira o desbloqueio de fato, abre a missão seguinte e
    grava o Resultado da atividade marcada, com o desfecho (`RN-09-68`); a
    declaração da equipe é julgada num ato para cada integrante declarado
    (`RF-09-156`); recusado, ela **permanece** com o veredito e o motivo, e o
    Guerreiro(a) entrega de novo, sem limite (`RN-05-20`, `RN-09-54`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    desbloqueio = _obter_desbloqueio_do_guerreiro(
        sessao_bd, id_da_missao=id_da_missao, guerreiro_id=id_do_guerreiro
    )
    # O percurso antes do julgamento separa o marco que este julgamento
    # alcança dos que já estavam alcançados, para cada Guerreiro(a) do grupo
    # (`RF-09-146`, design — decisão 4).
    trilha_id = (
        sessao_bd.get(Missao, desbloqueio.missao_id).trilha_id if desbloqueio is not None else None
    )
    grupo = (
        declaracoes_da_mesma_equipe(sessao_bd, desbloqueio)
        if desbloqueio is not None and desbloqueio.cumpriu is None
        else []
    )
    antes = {
        linha.guerreiro_id: missoes_desbloqueadas_pelo_guerreiro(
            sessao_bd, guerreiro_id=linha.guerreiro_id, trilha_id=trilha_id
        )
        for linha in grupo
    }
    julgado = julgar_desafio_pratico(
        sessao_bd,
        operador=operador,
        desbloqueio=desbloqueio,
        cumpriu=entrada.cumpriu,
        publicavel=entrada.publicavel,
        motivo=entrada.motivo,
        desfecho=entrada.desfecho,
    )
    entregues = []
    if julgado.cumpriu:
        for guerreiro_id, desbloqueadas_antes in antes.items():
            entregas = entregar_na_aprovacao(
                sessao_bd,
                operador=operador,
                guerreiro=sessao_bd.get(Persona, guerreiro_id),
                trilha_id=trilha_id,
                desbloqueadas_antes=desbloqueadas_antes,
            )
            if guerreiro_id == id_do_guerreiro:
                entregues = entregas
    sessao_bd.commit()
    saida = _saida_do_julgamento(julgado)
    assert saida is not None  # acabou de ser julgada
    saida.recompensas_entregues = [entrega.recompensa_de_marco_id for entrega in entregues]
    return saida


class SituacaoDoPraticoSaida(BaseModel):
    """A situação do desafio da missão para um Guerreiro(a), que a tela do
    lançamento lê para saber se pede o julgamento (`RF-09-150`, `RN-09-65`).
    `estado` é `sem_declaracao`, `aguardando`, `nao_cumpriu` ou `cumpriu`."""

    missao_id: uuid.UUID
    tipo_do_desafio: str | None
    forma_aceita: TipoDeProducaoDaCriacaoOriginal | None
    criterio_de_aceite: str | None
    estado: str
    motivo_do_julgamento: str | None
    comprovacao_entregue: ComprovacaoDoPraticoSaida | None
    exige_julgamento: bool
    atividade_do_pratico_id: uuid.UUID | None = None


@roteador.get("/missoes/{id_da_missao}/desbloqueios/{id_do_guerreiro}")
def ler_situacao_do_pratico_rota(
    id_da_missao: uuid.UUID,
    id_do_guerreiro: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    id_da_atividade: uuid.UUID | None = None,
) -> SituacaoDoPraticoSaida:
    """`RF-09-150`: ao Mestre autor da trilha e ao Admin — a posse é de
    `ler_situacao_do_pratico`, a mesma do julgamento. Com `id_da_atividade`,
    o julgamento só é exigido se ela é a marcada como prático (`RN-09-65`)."""
    missao = sessao_bd.get(Missao, id_da_missao)
    situacao = ler_situacao_do_pratico(
        sessao_bd,
        missao=missao,
        guerreiro_id=id_do_guerreiro,
        operador=sessao_bd.get(Persona, contexto.persona_id),
        atividade_id=id_da_atividade,
    )
    tipo = missao.tipo_do_desafio_de_desbloqueio
    return SituacaoDoPraticoSaida(
        missao_id=missao.id,
        tipo_do_desafio=tipo.value if tipo is not None else None,
        forma_aceita=missao.desafio_pratico_forma_de_comprovacao,
        criterio_de_aceite=missao.desafio_pratico_criterio_de_aceite,
        estado=situacao.estado,
        motivo_do_julgamento=situacao.desbloqueio.motivo_do_julgamento
        if situacao.desbloqueio is not None
        else None,
        comprovacao_entregue=_saida_da_comprovacao(missao, situacao.desbloqueio)
        if situacao.tem_pratico
        else None,
        exige_julgamento=situacao.exige_julgamento,
        atividade_do_pratico_id=missao.atividade_do_pratico_id,
    )


class ProgressoDaTrilhaSaida(BaseModel):
    trilha_id: uuid.UUID
    trilha_nome: str
    nivel_atual: int | None
    obrigatorias_desbloqueadas: int
    obrigatorias_totais: int
    pontos_regulares: int
    badges: list[str]


@roteador.get("/eu/progresso")
def obter_progresso_rota(
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> list[ProgressoDaTrilhaSaida]:
    """`RF-05-15`, `RF-05-16`, `RN-05-03`, `RN-05-04`: nível e quanto falta
    para o próximo, pontos e badges, por trilha inscrita — nível é
    percurso, nunca saldo de pontos. As recompensas conquistadas continuam
    servidas por `GET /v1/eu/recompensas`."""
    _exigir_guerreiro(contexto)
    progresso = consultar_progresso(sessao_bd, guerreiro_id=contexto.persona_id)
    return [
        ProgressoDaTrilhaSaida(
            trilha_id=item.trilha.id,
            trilha_nome=item.trilha.nome,
            nivel_atual=item.nivel_atual,
            obrigatorias_desbloqueadas=item.obrigatorias_desbloqueadas,
            obrigatorias_totais=item.obrigatorias_totais,
            pontos_regulares=item.pontos_regulares,
            badges=item.badges,
        )
        for item in progresso
    ]


class DesafioSaida(BaseModel):
    atividade: AtividadeSaida
    missao_id: uuid.UUID
    missao_titulo: str
    trilha_id: uuid.UUID
    trilha_titulo: str


class RecompensaDoDesafioExtraSaida(BaseModel):
    tipo_de_recurso_nome: str
    ponto_de_apoio_nome: str


class DesafioExtraDoGuerreiroSaida(BaseModel):
    id: uuid.UUID
    trilha_id: uuid.UUID
    trilha_nome: str
    missao_id: uuid.UUID | None
    missao_titulo: str | None
    modalidade: str
    formato: str
    criterio_de_atribuicao: str
    pontos_extras: int
    recompensa: RecompensaDoDesafioExtraSaida
    quantidade_disponivel: int
    quantidade_restante: int
    vigencia_inicio: date
    vigencia_fim: date


def _saida_do_desafio_extra_do_guerreiro(
    sessao_bd: Session, desafio: DesafioExtra
) -> DesafioExtraDoGuerreiroSaida:
    """A saída própria e enxuta do Guerreiro(a): nunca o nick do
    destinatário, a justificativa, o parecer, o motivo de recusa, o custeio,
    o aporte nem o lastro que a `DesafioExtraSaida` do proponente carrega
    (`RF-05-21`, `RN-05-21`, `RN-14-20`, design — decisão 5)."""
    trilha = sessao_bd.get(Trilha, desafio.trilha_id)
    missao = sessao_bd.get(Missao, desafio.missao_id) if desafio.missao_id is not None else None
    tipo_de_recurso = sessao_bd.get(TipoDeRecurso, desafio.tipo_de_recurso_id)
    ponto_de_apoio = sessao_bd.get(PontoDeApoio, desafio.ponto_de_apoio_id)
    return DesafioExtraDoGuerreiroSaida(
        id=desafio.id,
        trilha_id=trilha.id,
        trilha_nome=trilha.nome,
        missao_id=missao.id if missao is not None else None,
        missao_titulo=missao.titulo if missao is not None else None,
        modalidade=desafio.modalidade.value,
        formato=desafio.formato.value,
        criterio_de_atribuicao=desafio.criterio_de_atribuicao,
        pontos_extras=desafio.pontos_extras,
        recompensa=RecompensaDoDesafioExtraSaida(
            tipo_de_recurso_nome=tipo_de_recurso.nome,
            ponto_de_apoio_nome=ponto_de_apoio.nome,
        ),
        quantidade_disponivel=desafio.quantidade_disponivel,
        quantidade_restante=calcular_quantidade_restante_do_extra(sessao_bd, desafio=desafio),
        vigencia_inicio=desafio.vigencia_inicio,
        vigencia_fim=desafio.vigencia_fim,
    )


class MeusDesafiosSaida(BaseModel):
    semanais: list[DesafioSaida] = Field(default_factory=list)
    extras: list[DesafioExtraDoGuerreiroSaida] = Field(default_factory=list)


@roteador.get("/eu/desafios")
def listar_meus_desafios_rota(
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> MeusDesafiosSaida:
    """`RF-05-19`, `RF-05-20`, `RN-05-21`, `RN-05-06`: os dois conjuntos em
    aberto do Guerreiro(a) em sessão — os **semanais**, as atividades
    desbloqueadas de trilha inscrita sem Resultado lançado para ele
    (proposal — decisão de recorte, `desafios_em_aberto_do_guerreiro`), e os
    **extras**, os desafios extras publicados, vigentes e elegíveis a ele
    (`desafios_extras_elegiveis_do_guerreiro`). Sem nada em aberto, os dois
    conjuntos vazios, nunca erro (design — decisão 1). **BREAKING**: no
    lugar da lista de atividades que a rota devolvia até a fatia 6."""
    _exigir_guerreiro(contexto)
    atividades = desafios_em_aberto_do_guerreiro(sessao_bd, guerreiro_id=contexto.persona_id)
    semanais = []
    for atividade in atividades:
        missao = sessao_bd.get(Missao, atividade.missao_id)
        trilha = sessao_bd.get(Trilha, missao.trilha_id)
        semanais.append(
            DesafioSaida(
                atividade=saida_da_atividade(atividade),
                missao_id=missao.id,
                missao_titulo=missao.titulo,
                trilha_id=trilha.id,
                trilha_titulo=trilha.nome,
            )
        )

    desafios_extras = desafios_extras_elegiveis_do_guerreiro(
        sessao_bd, guerreiro_id=contexto.persona_id, hoje=agora().date()
    )
    extras = [
        _saida_do_desafio_extra_do_guerreiro(sessao_bd, desafio) for desafio in desafios_extras
    ]

    return MeusDesafiosSaida(semanais=semanais, extras=extras)


class RetomadaSaida(BaseModel):
    missao_id: uuid.UUID
    missao_titulo: str
    trilha_id: uuid.UUID
    trilha_titulo: str
    prazo: datetime


@roteador.get("/eu/retomadas")
def listar_minhas_retomadas_rota(
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> list[RetomadaSaida]:
    """`RF-05-79`, `RF-05-80`, `RN-05-38`, `RN-05-21`: as retomadas em
    aberto do Guerreiro(a) em sessão — missão, trilha e prazo de cada
    agendamento vencido sem produção. Sem nada em aberto, lista vazia, sem
    erro; a derivação já é de `retomadas_em_aberto_do_guerreiro`."""
    _exigir_guerreiro(contexto)
    retomadas = retomadas_em_aberto_do_guerreiro(sessao_bd, guerreiro_id=contexto.persona_id)
    return [
        RetomadaSaida(
            missao_id=item.missao.id,
            missao_titulo=item.missao.titulo,
            trilha_id=item.trilha.id,
            trilha_titulo=item.trilha.nome,
            prazo=item.prazo,
        )
        for item in retomadas
    ]
