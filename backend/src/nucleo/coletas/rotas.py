import uuid
from dataclasses import dataclass
from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, File, Form, Request, Response, UploadFile
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ..armazenamento.fabrica import dependencia_de_armazenamento
from ..armazenamento.porta import PortaDeArmazenamento
from ..autenticacao import (
    NOME_DO_CABECALHO_DE_DISPOSITIVO,
    ContextoDaSessao,
    exigir_credencial_de_dispositivo,
    exigir_persona,
)
from ..banco import obter_sessao
from ..erros import NaoEncontrado, PermissaoNegada, TipoEmUso
from ..paginacao import PaginaDeResultado, ParametrosDeListagem, contrato_de_listagem
from ..permissoes import Operacao, conferir_permissao, exigir_permissao
from ..personas.modelo import Credencial, Persona
from ..tempo import DataHoraComFuso
from ..trilhas.modelo import Missao
from .modelo import DesafioDeColeta, RegistroDeColeta, SerieDeColeta, TipoDeColeta
from .regra import (
    DesafioDisponivelSaida,
    DesafioPublicadoSaida,
    RegistroDoHistoricoSaida,
    SerieDoDesafioSaida,
    SerieDoGuerreiroSaida,
    TipoDeColetaSaida,
    abrir_serie_de_coleta,
    alterar_tipo_de_coleta,
    cadastrar_tipo_de_coleta,
    compor_amostra_de_auditoria,
    confirmar_registro_de_coleta,
    consultar_desafios_disponiveis,
    consultar_desafios_publicados,
    consultar_historico_da_serie,
    consultar_series_do_desafio,
    consultar_series_do_guerreiro,
    consultar_tipos_de_coleta,
    criar_desafio_de_coleta,
    desativar_tipo_de_coleta,
    emitir_credencial_de_dispositivo,
    excluir_tipo_de_coleta,
    gravar_registro_de_coleta,
    invalidar_registro_de_coleta,
    reativar_tipo_de_coleta,
    revogar_credencial_de_dispositivo,
)

roteador = APIRouter()


class CriarTipoDeColetaEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    nome: str = Field(min_length=1)
    forma_de_registro: str = Field(min_length=1)
    unidade: str | None = None
    faixa_minima: float | None = None
    faixa_maxima: float | None = None


@roteador.post("/tipos-de-coleta", status_code=201)
def cadastrar_tipo_de_coleta_rota(
    entrada: CriarTipoDeColetaEntrada,
    contexto: Annotated[
        ContextoDaSessao,
        Depends(exigir_permissao(Operacao.catalogo_de_tipos_de_coleta, "escreve")),
    ],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> TipoDeColetaSaida:
    """Restrita ao Admin — a recusa de qualquer outro papel, inclusive o
    Mestre, é 403 pela matriz de permissões (`RF-08-05`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    tipo = cadastrar_tipo_de_coleta(
        sessao_bd,
        operador=operador,
        nome=entrada.nome,
        forma_de_registro=entrada.forma_de_registro,
        unidade=entrada.unidade,
        faixa_minima=entrada.faixa_minima,
        faixa_maxima=entrada.faixa_maxima,
    )
    sessao_bd.commit()
    return _saida_do_tipo(tipo)


def _saida_do_tipo(tipo: TipoDeColeta) -> TipoDeColetaSaida:
    return TipoDeColetaSaida(
        id=tipo.id,
        nome=tipo.nome,
        forma_de_registro=tipo.forma_de_registro.value,
        unidade=tipo.unidade,
        faixa_minima=tipo.faixa_minima,
        faixa_maxima=tipo.faixa_maxima,
        ativo=tipo.ativo,
    )


def _buscar_tipo_de_coleta(sessao_bd: Session, id_do_tipo: uuid.UUID) -> TipoDeColeta:
    tipo = sessao_bd.get(TipoDeColeta, id_do_tipo)
    if tipo is None:
        raise NaoEncontrado(mensagem="Tipo de coleta não encontrado.")
    return tipo


class AlterarTipoDeColetaEntrada(BaseModel):
    """Campo ausente mantém; campo nulo retira — é assim que a troca para
    foto ou vídeo leva a unidade e a faixa embora (design — decisão 3)."""

    model_config = ConfigDict(extra="forbid")

    nome: str | None = None
    forma_de_registro: str | None = None
    unidade: str | None = None
    faixa_minima: float | None = None
    faixa_maxima: float | None = None


_ESCRITA_DO_CATALOGO = Depends(exigir_permissao(Operacao.catalogo_de_tipos_de_coleta, "escreve"))


@roteador.patch("/tipos-de-coleta/{id_do_tipo}")
def alterar_tipo_de_coleta_rota(
    id_do_tipo: uuid.UUID,
    entrada: AlterarTipoDeColetaEntrada,
    contexto: Annotated[ContextoDaSessao, _ESCRITA_DO_CATALOGO],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> TipoDeColetaSaida:
    """Restrita ao Admin — qualquer campo, inclusive a forma de registro
    (`RF-08-32`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    tipo = _buscar_tipo_de_coleta(sessao_bd, id_do_tipo)
    enviados = {campo: getattr(entrada, campo) for campo in entrada.model_fields_set}
    alterar_tipo_de_coleta(sessao_bd, tipo, operador=operador, **enviados)
    sessao_bd.commit()
    return _saida_do_tipo(tipo)


@roteador.post("/tipos-de-coleta/{id_do_tipo}/desativacao")
def desativar_tipo_de_coleta_rota(
    id_do_tipo: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, _ESCRITA_DO_CATALOGO],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> TipoDeColetaSaida:
    """Restrita ao Admin — o desafio já criado segue inalterado
    (`RF-08-32`, `RF-08-06`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    tipo = _buscar_tipo_de_coleta(sessao_bd, id_do_tipo)
    desativar_tipo_de_coleta(sessao_bd, tipo, operador=operador)
    sessao_bd.commit()
    return _saida_do_tipo(tipo)


@roteador.post("/tipos-de-coleta/{id_do_tipo}/reativacao")
def reativar_tipo_de_coleta_rota(
    id_do_tipo: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, _ESCRITA_DO_CATALOGO],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> TipoDeColetaSaida:
    """Restrita ao Admin (`RF-08-32`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    tipo = _buscar_tipo_de_coleta(sessao_bd, id_do_tipo)
    reativar_tipo_de_coleta(sessao_bd, tipo, operador=operador)
    sessao_bd.commit()
    return _saida_do_tipo(tipo)


@roteador.delete("/tipos-de-coleta/{id_do_tipo}", status_code=204)
def excluir_tipo_de_coleta_rota(
    id_do_tipo: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, _ESCRITA_DO_CATALOGO],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> Response:
    """Restrita ao Admin — só o tipo que nenhum desafio escolheu
    (`RN-08-30`, design — decisão 4)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    tipo = _buscar_tipo_de_coleta(sessao_bd, id_do_tipo)
    try:
        excluir_tipo_de_coleta(sessao_bd, tipo, operador=operador)
        sessao_bd.commit()
    except IntegrityError as exc:
        sessao_bd.rollback()
        raise TipoEmUso(campo="tipo_de_coleta_id") from exc
    return Response(status_code=204)


@roteador.get("/tipos-de-coleta", response_model=PaginaDeResultado[TipoDeColetaSaida])
def consultar_tipos_de_coleta_rota(
    parametros: Annotated[ParametrosDeListagem, Depends(contrato_de_listagem())],
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> PaginaDeResultado[TipoDeColetaSaida]:
    """Restrita ao Mestre, que escolhe o tipo ao declarar o desafio, e ao
    Admin que o cadastra — qualquer outro papel recebe 403 por
    `consultar_tipos_de_coleta`, fora da matriz de permissões do PRD-01 §4
    (`RF-09-27`, `RF-08-05`, `RF-01-28`, design — decisão 2)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    pagina = consultar_tipos_de_coleta(
        sessao_bd, operador=operador, cursor=parametros.cursor, tamanho=parametros.tamanho
    )
    sessao_bd.commit()
    return pagina


class CriarDesafioDeColetaEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    missao_id: uuid.UUID
    tipo_de_coleta_id: uuid.UUID
    cadencia: str = Field(min_length=1)
    vigencia_inicio: DataHoraComFuso
    vigencia_fim: DataHoraComFuso
    granularidade_exigida: str = Field(min_length=1)
    registros_que_pontuam_por_periodo: int


class DesafioDeColetaSaida(BaseModel):
    id: uuid.UUID
    missao_id: uuid.UUID
    tipo_de_coleta_id: uuid.UUID
    cadencia: str
    vigencia_inicio: datetime
    vigencia_fim: datetime
    granularidade_exigida: str
    registros_que_pontuam_por_periodo: int


@roteador.post("/desafios-de-coleta", status_code=201)
def criar_desafio_de_coleta_rota(
    entrada: CriarDesafioDeColetaEntrada,
    contexto: Annotated[
        ContextoDaSessao, Depends(exigir_permissao(Operacao.suas_trilhas_e_conteudos, "escreve"))
    ],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> DesafioDeColetaSaida:
    """Restrita ao Mestre autor da trilha da missão e ao Admin — a posse é
    conferida em `criar_desafio_de_coleta`, pela trilha alcançada a partir
    da missão (`RF-08-06`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    missao = sessao_bd.get(Missao, entrada.missao_id)
    # A missão carimbada é inexistente para a autoria (`RN-09-58`).
    if missao is not None and missao.removida_em is not None:
        raise NaoEncontrado(mensagem="Missão não encontrada.")
    desafio = criar_desafio_de_coleta(
        sessao_bd,
        operador=operador,
        missao=missao,
        tipo_de_coleta_id=entrada.tipo_de_coleta_id,
        cadencia=entrada.cadencia,
        vigencia_inicio=entrada.vigencia_inicio,
        vigencia_fim=entrada.vigencia_fim,
        granularidade_exigida=entrada.granularidade_exigida,
        registros_que_pontuam_por_periodo=entrada.registros_que_pontuam_por_periodo,
    )
    sessao_bd.commit()
    return DesafioDeColetaSaida(
        id=desafio.id,
        missao_id=desafio.missao_id,
        tipo_de_coleta_id=desafio.tipo_de_coleta_id,
        cadencia=desafio.cadencia.value,
        vigencia_inicio=desafio.vigencia_inicio,
        vigencia_fim=desafio.vigencia_fim,
        granularidade_exigida=desafio.granularidade_exigida.value,
        registros_que_pontuam_por_periodo=desafio.registros_que_pontuam_por_periodo,
    )


@roteador.get("/desafios-de-coleta", response_model=PaginaDeResultado[DesafioPublicadoSaida])
def consultar_desafios_publicados_rota(
    parametros: Annotated[ParametrosDeListagem, Depends(contrato_de_listagem())],
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> PaginaDeResultado[DesafioPublicadoSaida]:
    """Restrita ao Admin — a recusa de qualquer outro papel é 403, devolvida
    por `consultar_desafios_publicados` (`RF-02-17`, `RF-08-06`,
    `RF-01-28`). Leitura de acompanhamento da App 03: nunca cria, altera
    nem apaga desafio."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    return consultar_desafios_publicados(
        sessao_bd, operador=operador, cursor=parametros.cursor, tamanho=parametros.tamanho
    )


class AbrirSerieDeColetaEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    desafio_de_coleta_id: uuid.UUID
    local_id: uuid.UUID
    # Aceito e sempre ignorado: a série é sempre do Guerreiro(a) da sessão,
    # nunca do que vier no corpo (`RN-08-04`).
    coletor_id: uuid.UUID | None = None


class SerieDeColetaSaida(BaseModel):
    id: uuid.UUID
    desafio_de_coleta_id: uuid.UUID
    coletor_id: uuid.UUID
    local_id: uuid.UUID
    cadencia: str
    estado: str
    aberta_em: datetime
    ultima_medicao_valida_em: datetime | None


@roteador.post("/series-de-coleta", status_code=201)
def abrir_serie_de_coleta_rota(
    entrada: AbrirSerieDeColetaEntrada,
    contexto: Annotated[
        ContextoDaSessao, Depends(exigir_permissao(Operacao.seus_registros_de_coleta, "escreve"))
    ],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> SerieDeColetaSaida:
    """Restrita ao Guerreiro(a) — a recusa de qualquer outro papel é 403,
    devolvida por `abrir_serie_de_coleta` (`RF-08-07`, `RN-08-04`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    desafio = sessao_bd.get(DesafioDeColeta, entrada.desafio_de_coleta_id)
    serie = abrir_serie_de_coleta(
        sessao_bd,
        operador=operador,
        desafio=desafio,
        local_id=entrada.local_id,
    )
    sessao_bd.commit()
    return SerieDeColetaSaida(
        id=serie.id,
        desafio_de_coleta_id=serie.desafio_de_coleta_id,
        coletor_id=serie.coletor_id,
        local_id=serie.local_id,
        cadencia=serie.cadencia.value,
        estado=serie.estado.value,
        aberta_em=serie.aberta_em,
        ultima_medicao_valida_em=serie.ultima_medicao_valida_em,
    )


@roteador.get("/series-de-coleta/minhas", response_model=PaginaDeResultado[SerieDoGuerreiroSaida])
def consultar_series_do_guerreiro_rota(
    parametros: Annotated[ParametrosDeListagem, Depends(contrato_de_listagem())],
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> PaginaDeResultado[SerieDoGuerreiroSaida]:
    """Restrita ao Guerreiro(a) — a recusa de qualquer outro papel é 403,
    devolvida por `consultar_series_do_guerreiro` (`RF-08-17`,
    `RN-08-04`). Paginada como toda listagem do núcleo, sem exigir o
    filtro de comunidade: a sessão já recorta mais estreito do que ele
    (`RF-01-28`, `RF-01-18`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    pagina = consultar_series_do_guerreiro(
        sessao_bd, operador=operador, cursor=parametros.cursor, tamanho=parametros.tamanho
    )
    sessao_bd.commit()
    return pagina


@roteador.get(
    "/series-de-coleta/{id_da_serie}/registros",
    response_model=PaginaDeResultado[RegistroDoHistoricoSaida],
)
def consultar_historico_da_serie_rota(
    id_da_serie: uuid.UUID,
    parametros: Annotated[ParametrosDeListagem, Depends(contrato_de_listagem())],
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> PaginaDeResultado[RegistroDoHistoricoSaida]:
    """Restrita ao coletor da série — a recusa de qualquer outro papel e a
    de série de outro coletor são o mesmo 403, devolvido por
    `consultar_historico_da_serie` (`RF-05-37`, `RF-05-38`, `RN-05-21`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    serie = sessao_bd.get(SerieDeColeta, id_da_serie)
    pagina = consultar_historico_da_serie(
        sessao_bd,
        operador=operador,
        serie=serie,
        cursor=parametros.cursor,
        tamanho=parametros.tamanho,
    )
    sessao_bd.commit()
    return pagina


@roteador.get(
    "/desafios-de-coleta/disponiveis", response_model=PaginaDeResultado[DesafioDisponivelSaida]
)
def consultar_desafios_disponiveis_rota(
    parametros: Annotated[ParametrosDeListagem, Depends(contrato_de_listagem())],
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> PaginaDeResultado[DesafioDisponivelSaida]:
    """Restrita ao Guerreiro(a) — a recusa de qualquer outro papel é 403,
    devolvida por `consultar_desafios_disponiveis` (`RF-05-30`,
    `RN-05-24`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    pagina = consultar_desafios_disponiveis(
        sessao_bd, operador=operador, cursor=parametros.cursor, tamanho=parametros.tamanho
    )
    sessao_bd.commit()
    return pagina


@roteador.get(
    "/desafios-de-coleta/{id_do_desafio}/series",
    response_model=PaginaDeResultado[SerieDoDesafioSaida],
)
def consultar_series_do_desafio_rota(
    id_do_desafio: uuid.UUID,
    parametros: Annotated[ParametrosDeListagem, Depends(contrato_de_listagem())],
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> PaginaDeResultado[SerieDoDesafioSaida]:
    """Restrita ao Mestre autor do desafio e ao Admin — a posse é conferida
    em `consultar_series_do_desafio`, e qualquer outro recebe 403
    (`RF-09-154`). É por esta lista que o Mestre chega à série em que emite a
    credencial do sensor (`RF-09-152`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    pagina = consultar_series_do_desafio(
        sessao_bd,
        operador=operador,
        desafio_id=id_do_desafio,
        cursor=parametros.cursor,
        tamanho=parametros.tamanho,
    )
    sessao_bd.commit()
    return pagina


class EmitirCredencialDeDispositivoEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    serie_de_coleta_id: uuid.UUID
    identificador: str = Field(min_length=1)
    trilha_id: uuid.UUID


class CredencialDeDispositivoEmitidaSaida(BaseModel):
    """O segredo sai uma única vez, aqui (`RN-01-35`)."""

    id: uuid.UUID
    identificador: str
    segredo: str


@roteador.post("/credenciais/dispositivo", status_code=201)
def emitir_credencial_de_dispositivo_rota(
    entrada: EmitirCredencialDeDispositivoEntrada,
    contexto: Annotated[
        ContextoDaSessao,
        Depends(exigir_permissao(Operacao.credencial_de_dispositivo_dos_seus_desafios, "escreve")),
    ],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> CredencialDeDispositivoEmitidaSaida:
    """Restrita a Admin e ao Mestre autor do desafio da série — a posse é
    conferida em `emitir_credencial_de_dispositivo` (`RF-01-67`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    serie = sessao_bd.get(SerieDeColeta, entrada.serie_de_coleta_id)
    credencial, segredo = emitir_credencial_de_dispositivo(
        sessao_bd,
        operador=operador,
        serie=serie,
        identificador=entrada.identificador,
        trilha_id=entrada.trilha_id,
    )
    sessao_bd.commit()
    return CredencialDeDispositivoEmitidaSaida(
        id=credencial.id, identificador=credencial.identificador, segredo=segredo
    )


class RevogarCredencialDeDispositivoEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    motivo: str = Field(min_length=1)


@roteador.delete("/credenciais/dispositivo/{id_da_credencial}", status_code=204)
def revogar_credencial_de_dispositivo_rota(
    id_da_credencial: uuid.UUID,
    entrada: RevogarCredencialDeDispositivoEntrada,
    contexto: Annotated[
        ContextoDaSessao,
        Depends(exigir_permissao(Operacao.credencial_de_dispositivo_dos_seus_desafios, "escreve")),
    ],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> None:
    """Restrita a Admin e ao Mestre autor do desafio da série, a qualquer
    tempo, com motivo e autoria (`RF-01-68`). Não desfaz nada — a
    credencial só autentica (`RN-08-10`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    credencial = sessao_bd.get(Credencial, id_da_credencial)
    revogar_credencial_de_dispositivo(
        sessao_bd, credencial, operador=operador, motivo=entrada.motivo
    )
    sessao_bd.commit()


class RegistroDeColetaSaida(BaseModel):
    id: uuid.UUID
    serie_de_coleta_id: uuid.UUID
    valor: float | None
    unidade: str | None
    origem: str
    situacao: str
    a_conferir: bool
    comunidade_virtual_id: uuid.UUID
    pontos_creditados: int
    pontuou: bool
    momento_do_fato: datetime
    momento_do_registro: datetime


@dataclass(frozen=True)
class ContextoDoRegistro:
    coletor_id: uuid.UUID
    credencial_id: uuid.UUID | None


def _resolver_autenticacao_do_registro(
    request: Request,
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    serie_de_coleta_id: Annotated[uuid.UUID, Form()],
) -> ContextoDoRegistro:
    """Uma rota só, com dois autenticadores (PRD-08 §9): a credencial de
    dispositivo, quando o cabeçalho vem preenchido, ou a sessão de persona,
    como já era. Nunca os dois — o cabeçalho decide (`RN-08-23`)."""
    if request.headers.get(NOME_DO_CABECALHO_DE_DISPOSITIVO):
        contexto_dispositivo = exigir_credencial_de_dispositivo(
            request, sessao_bd, serie_de_coleta_id
        )
        return ContextoDoRegistro(
            coletor_id=contexto_dispositivo.coletor_id,
            credencial_id=contexto_dispositivo.credencial_id,
        )

    contexto_da_sessao = exigir_persona(request, sessao_bd)
    if not conferir_permissao(
        contexto_da_sessao.papel, "escreve", Operacao.seus_registros_de_coleta
    ):
        raise PermissaoNegada()
    return ContextoDoRegistro(coletor_id=contexto_da_sessao.persona_id, credencial_id=None)


@roteador.post("/registros-de-coleta", status_code=201)
def gravar_registro_de_coleta_rota(
    contexto: Annotated[ContextoDoRegistro, Depends(_resolver_autenticacao_do_registro)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    armazenamento: Annotated[PortaDeArmazenamento, Depends(dependencia_de_armazenamento)],
    serie_de_coleta_id: Annotated[uuid.UUID, Form()],
    momento_do_fato: Annotated[DataHoraComFuso, Form()],
    origem: Annotated[str, Form()],
    valor: Annotated[float | None, Form()] = None,
    unidade: Annotated[str | None, Form()] = None,
    midia: Annotated[UploadFile | None, File()] = None,
) -> RegistroDeColetaSaida:
    """Restrita ao coletor da série (`RF-08-08`), pela sessão dele ou pela
    credencial de dispositivo da série (`RF-08-14`); mídia entra por
    _multipart_ porque o tipo `foto`/`video` a exige como o próprio
    registro (`RF-08-21`)."""
    operador = sessao_bd.get(Persona, contexto.coletor_id)
    serie = sessao_bd.get(SerieDeColeta, serie_de_coleta_id)
    conteudo = midia.file.read() if midia is not None else None
    registro = gravar_registro_de_coleta(
        sessao_bd,
        operador=operador,
        serie=serie,
        momento_do_fato=momento_do_fato,
        origem=origem,
        credencial_de_dispositivo_id=contexto.credencial_id,
        valor=valor,
        unidade=unidade,
        midia_conteudo=conteudo,
        armazenamento=armazenamento,
    )
    sessao_bd.commit()
    return RegistroDeColetaSaida(
        id=registro.id,
        serie_de_coleta_id=registro.serie_de_coleta_id,
        valor=registro.valor,
        unidade=registro.unidade,
        origem=registro.origem.value,
        situacao=registro.situacao.value,
        a_conferir=registro.a_conferir,
        comunidade_virtual_id=registro.comunidade_virtual_id,
        pontos_creditados=registro.pontos_creditados,
        pontuou=registro.pontos_creditados > 0,
        momento_do_fato=registro.momento_do_fato,
        momento_do_registro=registro.momento_do_registro,
    )


class RegistroAuditadoSaida(BaseModel):
    id: uuid.UUID
    serie_de_coleta_id: uuid.UUID
    valor: float | None
    unidade: str | None
    origem: str
    situacao: str
    a_conferir: bool
    pontos_creditados: int
    momento_do_fato: datetime
    auditado_em: datetime | None
    auditado_por_id: uuid.UUID | None
    motivo_da_invalidacao: str | None


def _saida_do_registro_auditado(registro: RegistroDeColeta) -> RegistroAuditadoSaida:
    return RegistroAuditadoSaida(
        id=registro.id,
        serie_de_coleta_id=registro.serie_de_coleta_id,
        valor=registro.valor,
        unidade=registro.unidade,
        origem=registro.origem.value,
        situacao=registro.situacao.value,
        a_conferir=registro.a_conferir,
        pontos_creditados=registro.pontos_creditados,
        momento_do_fato=registro.momento_do_fato,
        auditado_em=registro.auditado_em,
        auditado_por_id=registro.auditado_por_id,
        motivo_da_invalidacao=registro.motivo_da_invalidacao,
    )


def _buscar_registro_de_coleta(
    sessao: Session, id_do_registro: uuid.UUID
) -> RegistroDeColeta | None:
    """`RegistroDeColeta.id` é único apesar da chave primária composta que o
    particionamento exige — a busca por ele sozinho é o caminho de toda
    rota que recebe só o id na URL (design — decisões)."""
    return sessao.query(RegistroDeColeta).filter_by(id=id_do_registro).first()


class AmostraDeAuditoriaSaida(BaseModel):
    itens: list[RegistroAuditadoSaida]


@roteador.get("/auditoria/amostra")
def consultar_amostra_de_auditoria_rota(
    contexto: Annotated[
        ContextoDaSessao, Depends(exigir_permissao(Operacao.auditoria_de_coleta, "escreve"))
    ],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> AmostraDeAuditoriaSaida:
    """Restrita ao Mestre — a amostra das séries dos seus desafios, 10% da
    semana com o mínimo de um mais todo "a conferir" (`RN-08-20`,
    PRD-08 §9)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    amostra = compor_amostra_de_auditoria(sessao_bd, operador=operador)
    sessao_bd.commit()
    return AmostraDeAuditoriaSaida(itens=[_saida_do_registro_auditado(item) for item in amostra])


@roteador.post("/registros/{id_do_registro}/confirmacao")
def confirmar_registro_de_coleta_rota(
    id_do_registro: uuid.UUID,
    contexto: Annotated[
        ContextoDaSessao, Depends(exigir_permissao(Operacao.auditoria_de_coleta, "escreve"))
    ],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> RegistroAuditadoSaida:
    """Restrita ao Mestre autor do desafio da série — a posse é conferida em
    `confirmar_registro_de_coleta`, que credita o "a conferir" e recusa
    registro já invalidado (`RF-08-29`, `RN-08-26`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    registro = _buscar_registro_de_coleta(sessao_bd, id_do_registro)
    registro = confirmar_registro_de_coleta(sessao_bd, registro, operador=operador)
    sessao_bd.commit()
    return _saida_do_registro_auditado(registro)


class InvalidarRegistroDeColetaEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    motivo: str = Field(min_length=1)


@roteador.post("/registros/{id_do_registro}/invalidacao")
def invalidar_registro_de_coleta_rota(
    id_do_registro: uuid.UUID,
    entrada: InvalidarRegistroDeColetaEntrada,
    contexto: Annotated[
        ContextoDaSessao, Depends(exigir_permissao(Operacao.auditoria_de_coleta, "escreve"))
    ],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> RegistroAuditadoSaida:
    """Restrita ao Mestre autor do desafio da série — a posse é conferida em
    `invalidar_registro_de_coleta`, que exige motivo e estorna o valor
    exato creditado (`RF-08-13`, `RN-08-09`)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    registro = _buscar_registro_de_coleta(sessao_bd, id_do_registro)
    registro = invalidar_registro_de_coleta(
        sessao_bd, registro, operador=operador, motivo=entrada.motivo
    )
    sessao_bd.commit()
    return _saida_do_registro_auditado(registro)
