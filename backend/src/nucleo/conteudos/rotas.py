import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from ..armazenamento.fabrica import dependencia_de_armazenamento
from ..armazenamento.porta import PortaDeArmazenamento
from ..autenticacao import ContextoDaSessao, exigir_persona
from ..banco import obter_sessao
from ..erros import NaoEncontrado
from ..personas.modelo import Persona
from ..trilhas.modelo import Missao
from .modelo import AutoriaDoConteudo, ConteudoDaMissao, TipoDeConteudo
from .regra import (
    abrir_envio,
    confirmar_envio,
    corrigir_conteudo,
    criar_conteudo,
    ler_arquivo_do_conteudo,
    mover_conteudo,
    remover_conteudo,
)

roteador = APIRouter()


class ConteudoSaida(BaseModel):
    id: uuid.UUID
    missao_id: uuid.UUID
    ordem: int
    tipo: TipoDeConteudo
    corpo: str | None
    endereco: str | None
    referencia: str | None
    tamanho: int | None
    autoria: AutoriaDoConteudo
    fonte: str | None


def saida_do_conteudo(conteudo: ConteudoDaMissao) -> ConteudoSaida:
    return ConteudoSaida(
        id=conteudo.id,
        missao_id=conteudo.missao_id,
        ordem=conteudo.ordem,
        tipo=conteudo.tipo,
        corpo=conteudo.corpo,
        endereco=conteudo.endereco,
        referencia=conteudo.referencia,
        tamanho=conteudo.tamanho,
        autoria=conteudo.autoria,
        fonte=conteudo.fonte,
    )


def _obter_missao(sessao_bd: Session, id_da_missao: uuid.UUID) -> Missao:
    missao = sessao_bd.get(Missao, id_da_missao)
    # A missão carimbada é inexistente para a autoria (`RN-09-58`).
    if missao is None or missao.removida_em is not None:
        raise NaoEncontrado(mensagem="Missão não encontrada.")
    return missao


def _obter_conteudo(sessao_bd: Session, id_do_conteudo: uuid.UUID) -> ConteudoDaMissao:
    conteudo = sessao_bd.get(ConteudoDaMissao, id_do_conteudo)
    if conteudo is None:
        raise NaoEncontrado(mensagem="Conteúdo não encontrado.")
    return conteudo


class CriarConteudoEntrada(BaseModel):
    """`ordem` **não** é campo do corpo: o núcleo a atribui, posterior à dos
    conteúdos que a missão já tem. Com `extra="forbid"`, mandá-la responde
    422 — enquanto o cliente a declarava, ele declarava sempre 1
    (`RF-09-126`, design — decisão 2)."""

    model_config = ConfigDict(extra="forbid")

    tipo: str
    corpo: str | None = None
    endereco: str | None = None
    autoria: str
    fonte: str | None = None


@roteador.post("/missoes/{id_da_missao}/conteudos", status_code=201)
def criar_conteudo_rota(
    id_da_missao: uuid.UUID,
    entrada: CriarConteudoEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> ConteudoSaida:
    """`RF-09-14`, `RF-09-15`: a autoria estrita e a coerência de cada tipo
    já são de `criar_conteudo` (design — decisão 4)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    missao = _obter_missao(sessao_bd, id_da_missao)
    conteudo = criar_conteudo(
        sessao_bd,
        operador=operador,
        missao=missao,
        tipo=entrada.tipo,
        corpo=entrada.corpo,
        endereco=entrada.endereco,
        autoria=entrada.autoria,
        fonte=entrada.fonte,
    )
    sessao_bd.commit()
    return saida_do_conteudo(conteudo)


class CorrigirConteudoEntrada(BaseModel):
    """Redeclara os campos **mutáveis**, no molde do `PATCH` do artefato do
    Mestre: a correção substitui o conjunto, não remenda campo a campo.
    `tipo` é aceito só para ser recusado com motivo (`RN-09-45`)."""

    model_config = ConfigDict(extra="forbid")

    tipo: str | None = None
    corpo: str | None = None
    endereco: str | None = None
    autoria: str
    fonte: str | None = None


@roteador.patch("/conteudos/{id_do_conteudo}")
def corrigir_conteudo_rota(
    id_do_conteudo: uuid.UUID,
    entrada: CorrigirConteudoEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> ConteudoSaida:
    """`RF-09-123`: a autoria estrita, a coerência do tipo e a recusa de
    trocar o tipo são de `corrigir_conteudo`."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    conteudo = _obter_conteudo(sessao_bd, id_do_conteudo)
    conteudo = corrigir_conteudo(
        sessao_bd,
        conteudo,
        operador=operador,
        tipo=entrada.tipo,
        corpo=entrada.corpo,
        endereco=entrada.endereco,
        autoria=entrada.autoria,
        fonte=entrada.fonte,
    )
    sessao_bd.commit()
    return saida_do_conteudo(conteudo)


@roteador.delete("/conteudos/{id_do_conteudo}", status_code=204)
def remover_conteudo_rota(
    id_do_conteudo: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    armazenamento: Annotated[PortaDeArmazenamento, Depends(dependencia_de_armazenamento)],
) -> None:
    """`RF-09-124`: apaga a linha e os bytes, nesta ordem — a guarda de
    autoria e a falha de camada são de `remover_conteudo`."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    conteudo = _obter_conteudo(sessao_bd, id_do_conteudo)
    remover_conteudo(sessao_bd, conteudo, operador=operador, armazenamento=armazenamento)
    sessao_bd.commit()


class MoverConteudoEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    direcao: str


@roteador.post("/conteudos/{id_do_conteudo}/ordem")
def mover_conteudo_rota(
    id_do_conteudo: uuid.UUID,
    entrada: MoverConteudoEntrada,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
) -> ConteudoSaida:
    """`RF-09-126`: substantivo de ação, no molde de
    `/trilhas/{id}/publicacao` — a troca com o vizinho e as recusas de
    extremo são de `mover_conteudo`."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    conteudo = _obter_conteudo(sessao_bd, id_do_conteudo)
    conteudo = mover_conteudo(sessao_bd, conteudo, operador=operador, direcao=entrada.direcao)
    sessao_bd.commit()
    return saida_do_conteudo(conteudo)


class AbrirEnvioEntrada(BaseModel):
    model_config = ConfigDict(extra="forbid")

    tipo_mime: str
    tamanho_declarado: int


class AbrirEnvioSaida(BaseModel):
    endereco_da_sessao: str


@roteador.post("/conteudos/{id_do_conteudo}/arquivo", status_code=201)
def abrir_envio_rota(
    id_do_conteudo: uuid.UUID,
    entrada: AbrirEnvioEntrada,
    requisicao: Request,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    armazenamento: Annotated[PortaDeArmazenamento, Depends(dependencia_de_armazenamento)],
) -> AbrirEnvioSaida:
    """`RF-09-16` a `RF-09-19`, `RF-09-115`: abre a sessão retomável — a
    autoria, o formato e o teto já são de `abrir_envio` (design — decisões
    1, 2)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    conteudo = _obter_conteudo(sessao_bd, id_do_conteudo)
    # A origem de quem vai enviar os bytes vai com a abertura da sessão: o
    # envio parte do navegador e o armazenamento é outra origem, que só o
    # aceita sabendo de onde vem (`RF-09-19`, design — decisão 3).
    endereco = abrir_envio(
        sessao_bd,
        conteudo,
        operador=operador,
        tipo_mime=entrada.tipo_mime,
        tamanho_declarado=entrada.tamanho_declarado,
        armazenamento=armazenamento,
        origem=requisicao.headers.get("Origin"),
    )
    sessao_bd.commit()
    return AbrirEnvioSaida(endereco_da_sessao=endereco)


@roteador.patch("/conteudos/{id_do_conteudo}/arquivo")
def confirmar_envio_rota(
    id_do_conteudo: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    armazenamento: Annotated[PortaDeArmazenamento, Depends(dependencia_de_armazenamento)],
) -> ConteudoSaida:
    """Confirma o envio encerrado pelo cliente — só agora o conteúdo passa
    a servir bytes, depois de o armazenamento confirmar o tamanho real
    (`RF-09-16`, `RF-09-17`, design — decisão 1)."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    conteudo = _obter_conteudo(sessao_bd, id_do_conteudo)
    conteudo = confirmar_envio(sessao_bd, conteudo, operador=operador, armazenamento=armazenamento)
    sessao_bd.commit()
    return saida_do_conteudo(conteudo)


@roteador.get("/conteudos/{id_do_conteudo}/arquivo")
def ler_arquivo_do_conteudo_rota(
    id_do_conteudo: uuid.UUID,
    contexto: Annotated[ContextoDaSessao, Depends(exigir_persona)],
    sessao_bd: Annotated[Session, Depends(obter_sessao)],
    armazenamento: Annotated[PortaDeArmazenamento, Depends(dependencia_de_armazenamento)],
) -> Response:
    """`RF-05-11`, `RF-09-25`: os bytes do arquivo, ao Mestre autor da
    trilha e ao Guerreiro(a) inscrito nela — a autorização e o 404 do
    conteúdo sem arquivo são de `ler_arquivo_do_conteudo` (design —
    decisão 3). Sem esta rota, nem a pré-visualização do Mestre nem a tela
    do Guerreiro(a) exibiam imagem ou vídeo: mostravam a referência do
    armazenamento como se fosse o conteúdo."""
    operador = sessao_bd.get(Persona, contexto.persona_id)
    conteudo = _obter_conteudo(sessao_bd, id_do_conteudo)
    arquivo = ler_arquivo_do_conteudo(
        sessao_bd, conteudo, operador=operador, armazenamento=armazenamento
    )
    return Response(content=arquivo.bytes_do_arquivo, media_type=arquivo.tipo_mime)
