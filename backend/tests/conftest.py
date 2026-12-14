import base64
import itertools
import os
import uuid
from dataclasses import dataclass
from datetime import UTC, date, datetime, timedelta
from decimal import Decimal
from types import SimpleNamespace
from typing import Annotated

import pytest
from fastapi import APIRouter, Depends
from fastapi.testclient import TestClient
from pydantic import BaseModel
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

from nucleo.aportes.modelo import Aporte, FormaDeAporte, SituacaoDeRessarcimento
from nucleo.aportes.modelo import OrigemDoRegistro as OrigemDoRegistroDoAporte
from nucleo.auditoria.modelo import Auditoria
from nucleo.aulas.modelo import Aula, ModoDeComprovacao, Presenca, RecursoDeclaradoDaAula
from nucleo.autenticacao import exigir_persona
from nucleo.banco import Base, obter_sessao
from nucleo.bibliografias.modelo import BibliografiaDaMissao
from nucleo.biometria.cifra import cifrar_descritor
from nucleo.biometria.modelo import MedicaoDoLimiar
from nucleo.biometria.regra import DIMENSAO_DO_DESCRITOR
from nucleo.catalogo_avulso.modelo import (
    ItemDeCatalogoAvulso,
    OrigemDoCadastroDoItem,
    SituacaoDeHomologacao,
)
from nucleo.chaves.conferencia import ContextoDaChave, exigir_chave_de_aplicacao
from nucleo.chaves.modelo import ChaveDeAplicacao, NaturezaDaChave, SituacaoDaChave
from nucleo.chaves.segredo import calcular_resumo, gerar_segredo, montar_chave_completa
from nucleo.coletas.modelo import (
    Cadencia,
    DesafioDeColeta,
    EstadoDaSerie,
    FormaDeRegistro,
    OrigemDoRegistro,
    RegistroDeColeta,
    SerieDeColeta,
    SituacaoDoRegistro,
    TipoDeColeta,
)
from nucleo.comunidades.modelo import ComunidadeVirtual, VinculoDoMestre, VinculoJogador
from nucleo.configuracao import Configuracao, obter_configuracao
from nucleo.consentimentos.modelo import (
    Consentimento,
    DecisaoDeConsentimento,
    OrigemDoConsentimento,
    TipoDeConsentimento,
)
from nucleo.conteudos.modelo import AutoriaDoConteudo, ConteudoDaMissao, TipoDeConteudo
from nucleo.criacoes_originais.modelo import (
    CriacaoOriginal,
    SituacaoDaCriacaoOriginal,
    TipoDeProducaoDaCriacaoOriginal,
)
from nucleo.culminancias.modelo import Culminancia, ModalidadeDaCulminancia
from nucleo.desafios_extras.modelo import (
    CusteioDoDesafioExtra,
    DesafioExtra,
    FormatoDoDesafioExtra,
    Modalidade,
    SituacaoDoDesafioExtra,
)
from nucleo.equipes.modelo import Equipe, IntegranteDaEquipe
from nucleo.fila.modelo import SituacaoDaSolicitacao, SolicitacaoDeChave, SolicitacaoDeParticipacao
from nucleo.fila.regra import avaliar_solicitacao_de_chave, registrar_solicitacao_de_chave
from nucleo.livro_razao.modelo import DestinacaoDoAporte, Lancamento, NaturezaDoLancamento
from nucleo.locais.modelo import Local, NivelDoLocal
from nucleo.paginacao import PaginaDeResultado, ParametrosDeListagem, contrato_de_listagem
from nucleo.patrimonio.modelo import AnotacaoDaFichaDeVida, ItemPatrimonial, TeorDaAnotacao
from nucleo.personas.modelo import (
    Credencial,
    Nick,
    Papel,
    Persona,
    TipoDeCredencial,
)
from nucleo.personas.senha import calcular_hash
from nucleo.poderes.modelo import NaturezaDoPoder, PapelDoPoder, Poder, VigenciaDoPoder
from nucleo.ponto_extra.modelo import PontoExtra
from nucleo.pontos_de_apoio.modelo import PontoDeApoio
from nucleo.pontuacao.modelo import Badge, Nivel, PontoRegular, TipoDeBadge
from nucleo.principal import criar_app, incluir_roteador_de_dados
from nucleo.protecao.freio import exigir_freio_por_origem
from nucleo.recompensas_de_marco.modelo import EntregaDeRecompensa, RecompensaDeMarco
from nucleo.recursos.modelo import (
    FinalidadeDoRecurso,
    NaturezaDoRecurso,
    PrecoDeReferencia,
    TipoDeRecurso,
    ValorDeReferencia,
)
from nucleo.reservas.modelo import EstadoDaReserva, Reserva
from nucleo.responsaveis.modelo import VinculoResponsavel
from nucleo.ressarcimentos.modelo import Ressarcimento
from nucleo.sessoes.modelo import ComoAutenticou, Sessao
from nucleo.sessoes.token import calcular_resumo as calcular_resumo_do_token
from nucleo.sessoes.token import gerar_token
from nucleo.tempo import DataHoraComFuso
from nucleo.termos.modelo import LeituraDeTermo, Termo
from nucleo.trilhas.modelo import (
    Atividade,
    DesbloqueioDaMissao,
    EtapaDoCiclo,
    FormatoDeAtividade,
    InscricaoNaTrilha,
    Missao,
    ModalidadeDeAtividade,
    SituacaoDaTrilha,
    TipoDeDesafioDeDesbloqueio,
    Trilha,
)
from nucleo.trocas.modelo import Troca

DSN_DE_TESTE = os.environ.get(
    "CG_DSN_BANCO_TESTE",
    "postgresql+psycopg://comunidade:comunidade@localhost:5432/comunidade_game_teste",
)

# A dimensão é a **do núcleo**, não uma própria da suíte: foi a dimensão
# própria que manteve os testes verdes enquanto produção recusava toda captura
# por esperar outro tamanho. Importada, um número errado quebra o teste.
# Chave fixa para que a cifra e a decifra sejam determinísticas dentro da suíte.
DIMENSAO_DE_TESTE_DO_DESCRITOR = DIMENSAO_DO_DESCRITOR


def descritor_de_teste(valor: float = 0.1) -> list[float]:
    """Descritor do tamanho que o núcleo exige, com todas as posições no mesmo
    valor: dois descritores assim ficam a `32 * |a - b|` de distância, o que
    torna previsível quando conferem e quando não conferem, contra o limiar da
    suíte."""
    return [valor] * DIMENSAO_DO_DESCRITOR


CHAVE_DE_CIFRAGEM_DE_TESTE = base64.urlsafe_b64encode(b"0" * 32).decode()


def _trocar_now_por_clock_timestamp(motor):
    """A transação única por teste (fixture `conexao`) congela `now()` no
    instante em que abre — confirmado no `psql`, com `SAVEPOINT` e
    `pg_sleep` entre eles. Toda coluna com `server_default=func.now()`
    (`nucleo.autoria`, `nucleo.tempo`) gravaria o mesmo instante em cada
    `commit()` do teste, e a regra que lê "a mais recente" por ela
    (`func.max(registrado_em)`) deixaria de distinguir ordem dentro de um
    teste. Troca só no catálogo do banco de teste, depois do `create_all` —
    `backend/src/` continua declarando `func.now()` (design.md — Decisions
    6)."""
    with motor.begin() as conexao:
        colunas = conexao.execute(
            text(
                "SELECT table_name, column_name FROM information_schema.columns "
                "WHERE table_schema = 'public' AND column_default = 'now()'"
            )
        ).all()
        for tabela, coluna in colunas:
            conexao.execute(
                text(
                    f'ALTER TABLE "{tabela}" ALTER COLUMN "{coluna}" SET DEFAULT clock_timestamp()'
                )
            )


@pytest.fixture(scope="session")
def engine():
    motor = create_engine(DSN_DE_TESTE)
    Base.metadata.create_all(motor)
    _trocar_now_por_clock_timestamp(motor)
    yield motor
    Base.metadata.drop_all(motor)
    motor.dispose()


@pytest.fixture
def conexao(engine):
    conexao = engine.connect()
    transacao = conexao.begin()
    yield conexao
    transacao.rollback()
    conexao.close()


@pytest.fixture
def sessao(request, engine):
    # `banco_compartilhado` (design.md — Decisions 4): o teste precisa de uma
    # segunda conexão vendo dado realmente gravado — recebe sessão presa ao
    # `engine`, e só ele paga a limpeza por `TRUNCATE` no teardown.
    if request.node.get_closest_marker("banco_compartilhado") is not None:
        fabrica = sessionmaker(bind=engine, expire_on_commit=False)
        sessao = fabrica()
        yield sessao
        sessao.rollback()
        # `TRUNCATE`, ao contrário de `DELETE`, não dispara o trigger de linha
        # que recusa remoção em `consentimento` (RN-01-12) — é o que permite
        # limpar o banco entre testes sem violar a imutabilidade que a
        # própria fatia exige.
        nomes_das_tabelas = ", ".join(f'"{tabela.name}"' for tabela in Base.metadata.sorted_tables)
        sessao.execute(text(f"TRUNCATE TABLE {nomes_das_tabelas} CASCADE"))
        sessao.commit()
        sessao.close()
        return

    # Cada teste roda dentro de uma transação desfeita no fim, sobre a mesma
    # conexão que o SQL cru dos testes usa — nada chega a ser commitado no
    # banco, e o `TRUNCATE` deixa de ser necessário (design.md — Decisions 1).
    conexao = request.getfixturevalue("conexao")
    fabrica = sessionmaker(
        bind=conexao, expire_on_commit=False, join_transaction_mode="create_savepoint"
    )
    sessao = fabrica()
    yield sessao
    sessao.close()


@pytest.fixture
def configuracao(tmp_path):
    return Configuracao(
        ambiente="desenvolvimento",
        dsn_banco=DSN_DE_TESTE,
        identidade_fundador="fundador-de-teste@example.org",
        sessao_adulto_duracao=timedelta(hours=8),
        sessao_guerreiro_duracao=timedelta(hours=4),
        biometria_chave_de_cifragem=CHAVE_DE_CIFRAGEM_DE_TESTE,
        argon2_memoria_kib=8,
        argon2_iteracoes=1,
        argon2_paralelismo=1,
        pin_iteracoes=1_000,
        armazenamento_diretorio_local=str(tmp_path / "armazenamento"),
        armazenamento_diretorio_sessoes_locais=str(tmp_path / "armazenamento-sessoes"),
    )


def _montar_roteador_de_teste() -> APIRouter:
    """Rotas de exercício: nenhuma fatia de domínio existe ainda nesta change —
    o contrato de `/v1` é testado aqui, sem entrar no app de produção."""
    roteador = APIRouter()

    @roteador.get("/publica")
    def publica(contexto: Annotated[ContextoDaChave, Depends(exigir_chave_de_aplicacao)]):
        return {"aplicacao": contexto.aplicacao, "ambiente": contexto.ambiente}

    @roteador.get("/autenticada", dependencies=[Depends(exigir_persona)])
    def autenticada():
        return {"ok": True}

    @roteador.get("/itens", response_model=PaginaDeResultado[str])
    def itens(
        parametros: Annotated[
            ParametrosDeListagem, Depends(contrato_de_listagem(frozenset({"cor"})))
        ],
    ):
        return PaginaDeResultado(itens=list(parametros.filtros.values()), proximo_cursor=None)

    @roteador.get("/itens-de-comunidade", response_model=PaginaDeResultado[str])
    def itens_de_comunidade(
        parametros: Annotated[
            ParametrosDeListagem,
            Depends(contrato_de_listagem(filtro_comunidade_obrigatorio=True)),
        ],
    ):
        return PaginaDeResultado(itens=[parametros.filtros["comunidade"]], proximo_cursor=None)

    class EventoEntrada(BaseModel):
        momento_do_fato: DataHoraComFuso

    @roteador.post("/eventos")
    def eventos(entrada: EventoEntrada):
        return {"momento_do_fato": entrada.momento_do_fato.isoformat()}

    @roteador.get("/quebra")
    def quebra():
        raise RuntimeError("falha proposital de teste")

    @roteador.post(
        "/formulario-participacao",
        dependencies=[Depends(exigir_freio_por_origem("formulario_participacao"))],
    )
    def formulario_participacao():
        return {"ok": True}

    @roteador.post(
        "/formulario-dados",
        dependencies=[Depends(exigir_freio_por_origem("formulario_dados"))],
    )
    def formulario_dados():
        return {"ok": True}

    return roteador


@pytest.fixture
def app(sessao, configuracao):
    from nucleo.aportes.rotas import roteador as roteador_de_aportes
    from nucleo.armazenamento.rotas import roteador as roteador_de_armazenamento
    from nucleo.assistente.rotas import roteador as roteador_de_assistente
    from nucleo.atividades.rotas import roteador as roteador_de_atividades
    from nucleo.auditoria.rotas import roteador as roteador_de_auditoria
    from nucleo.aulas.rotas import roteador as roteador_de_aulas
    from nucleo.bibliografias.rotas import roteador as roteador_de_bibliografias
    from nucleo.biometria.rotas import roteador as roteador_de_biometria
    from nucleo.catalogo_avulso.rotas import roteador as roteador_de_catalogo_avulso
    from nucleo.chaves.rotas import roteador as roteador_de_chaves
    from nucleo.ciclo.rotas import roteador as roteador_de_ciclo
    from nucleo.coletas.rotas import roteador as roteador_de_coletas
    from nucleo.comunidades.rotas import roteador as roteador_de_comunidades
    from nucleo.consentimentos.rotas import roteador as roteador_de_consentimentos
    from nucleo.conteudo_institucional.rotas import roteador as roteador_de_conteudo_institucional
    from nucleo.conteudos.rotas import roteador as roteador_de_conteudos
    from nucleo.criacoes_originais.rotas import roteador as roteador_de_criacoes_originais
    from nucleo.cuidado_do_bem.rotas import roteador as roteador_do_cuidado_do_bem
    from nucleo.culminancias.rotas import roteador as roteador_de_culminancias
    from nucleo.desafios_extras.rotas import roteador as roteador_de_desafios_extras
    from nucleo.efetividade_do_apoio.rotas import roteador as roteador_de_efetividade_do_apoio
    from nucleo.equipes.rotas import roteador as roteador_de_equipes
    from nucleo.evolucao.rotas import roteador as roteador_de_evolucao
    from nucleo.favoritos.rotas import roteador as roteador_de_favoritos
    from nucleo.fila.rotas import roteador as roteador_de_fila
    from nucleo.historico_de_pontuacao.rotas import roteador as roteador_de_historico
    from nucleo.jogos.rotas import roteador as roteador_de_jogos
    from nucleo.livro_razao.rotas import roteador as roteador_de_livro_razao
    from nucleo.locais.rotas import roteador as roteador_de_locais
    from nucleo.missoes_do_apoiador.rotas import roteador as roteador_de_missoes_do_apoiador
    from nucleo.necessidades.rotas import roteador as roteador_de_necessidades
    from nucleo.ocorrencias_de_conduta.rotas import roteador as roteador_de_ocorrencias_de_conduta
    from nucleo.ods.rotas import roteador as roteador_de_ods
    from nucleo.painel_do_dia.rotas import roteador as roteador_de_painel_do_dia
    from nucleo.patrimonio.rotas import roteador as roteador_de_patrimonio
    from nucleo.personas.rotas import roteador as roteador_de_personas
    from nucleo.pin_de_confirmacao.rotas import roteador as roteador_de_pin_de_confirmacao
    from nucleo.poder_sustentador.rotas import roteador as roteador_de_poder_sustentador
    from nucleo.poderes.rotas import roteador as roteador_de_poderes
    from nucleo.ponto_extra.rotas import roteador as roteador_de_ponto_extra
    from nucleo.pontos_de_apoio.rotas import roteador as roteador_de_pontos_de_apoio
    from nucleo.pontuacao.rotas import roteador as roteador_de_pontuacao
    from nucleo.prestacao_de_contas.rotas import roteador as roteador_de_prestacao_de_contas
    from nucleo.producoes.rotas import roteador as roteador_de_producoes
    from nucleo.quiz.rotas import roteador as roteador_de_quiz
    from nucleo.recompensas_de_marco.rotas import roteador as roteador_de_recompensas_de_marco
    from nucleo.recursos.rotas import roteador as roteador_de_recursos
    from nucleo.responsaveis.rotas import roteador as roteador_de_responsaveis
    from nucleo.ressarcimentos.rotas import roteador as roteador_de_ressarcimentos
    from nucleo.resultados.rotas import roteador as roteador_de_resultados
    from nucleo.selos_do_apoiador.rotas import roteador as roteador_de_selos_do_apoiador
    from nucleo.sessoes.rotas import roteador as roteador_de_sessoes
    from nucleo.solicitacoes_do_responsavel.rotas import (
        roteador as roteador_de_solicitacoes_do_responsavel,
    )
    from nucleo.termos.rotas import roteador as roteador_de_termos
    from nucleo.transparencia.rotas import roteador as roteador_de_transparencia
    from nucleo.trilhas.rotas import roteador as roteador_de_trilhas
    from nucleo.trocas.rotas import roteador as roteador_de_trocas
    from nucleo.vinculo_do_guerreiro.rotas import roteador as roteador_de_vinculo_do_guerreiro
    from nucleo.vitrine.rotas import roteador as roteador_de_vitrine

    aplicacao = criar_app()
    aplicacao.dependency_overrides[obter_sessao] = lambda: sessao
    aplicacao.dependency_overrides[obter_configuracao] = lambda: configuracao
    incluir_roteador_de_dados(aplicacao, _montar_roteador_de_teste())
    incluir_roteador_de_dados(aplicacao, roteador_de_personas)
    incluir_roteador_de_dados(aplicacao, roteador_de_sessoes)
    incluir_roteador_de_dados(aplicacao, roteador_de_pin_de_confirmacao)
    incluir_roteador_de_dados(aplicacao, roteador_de_responsaveis)
    incluir_roteador_de_dados(aplicacao, roteador_de_evolucao)
    incluir_roteador_de_dados(aplicacao, roteador_de_biometria)
    incluir_roteador_de_dados(aplicacao, roteador_de_auditoria)
    incluir_roteador_de_dados(aplicacao, roteador_de_fila)
    incluir_roteador_de_dados(aplicacao, roteador_de_chaves)
    incluir_roteador_de_dados(aplicacao, roteador_de_vitrine)
    incluir_roteador_de_dados(aplicacao, roteador_de_jogos)
    incluir_roteador_de_dados(aplicacao, roteador_de_comunidades)
    incluir_roteador_de_dados(aplicacao, roteador_de_locais)
    incluir_roteador_de_dados(aplicacao, roteador_de_coletas)
    incluir_roteador_de_dados(aplicacao, roteador_de_pontos_de_apoio)
    incluir_roteador_de_dados(aplicacao, roteador_de_recursos)
    incluir_roteador_de_dados(aplicacao, roteador_de_livro_razao)
    incluir_roteador_de_dados(aplicacao, roteador_de_aportes)
    incluir_roteador_de_dados(aplicacao, roteador_de_aulas)
    incluir_roteador_de_dados(aplicacao, roteador_de_necessidades)
    incluir_roteador_de_dados(aplicacao, roteador_de_poder_sustentador)
    incluir_roteador_de_dados(aplicacao, roteador_de_poderes)
    incluir_roteador_de_dados(aplicacao, roteador_de_prestacao_de_contas)
    incluir_roteador_de_dados(aplicacao, roteador_de_ressarcimentos)
    incluir_roteador_de_dados(aplicacao, roteador_de_catalogo_avulso)
    incluir_roteador_de_dados(aplicacao, roteador_de_trocas)
    incluir_roteador_de_dados(aplicacao, roteador_de_patrimonio)
    incluir_roteador_de_dados(aplicacao, roteador_de_recompensas_de_marco)
    incluir_roteador_de_dados(aplicacao, roteador_de_trilhas)
    incluir_roteador_de_dados(aplicacao, roteador_de_atividades)
    incluir_roteador_de_dados(aplicacao, roteador_de_culminancias)
    incluir_roteador_de_dados(aplicacao, roteador_do_cuidado_do_bem)
    incluir_roteador_de_dados(aplicacao, roteador_de_criacoes_originais)
    incluir_roteador_de_dados(aplicacao, roteador_de_ods)
    incluir_roteador_de_dados(aplicacao, roteador_de_resultados)
    incluir_roteador_de_dados(aplicacao, roteador_de_ocorrencias_de_conduta)
    incluir_roteador_de_dados(aplicacao, roteador_de_quiz)
    incluir_roteador_de_dados(aplicacao, roteador_de_equipes)
    incluir_roteador_de_dados(aplicacao, roteador_de_consentimentos)
    incluir_roteador_de_dados(aplicacao, roteador_de_ponto_extra)
    incluir_roteador_de_dados(aplicacao, roteador_de_historico)
    incluir_roteador_de_dados(aplicacao, roteador_de_conteudos)
    incluir_roteador_de_dados(aplicacao, roteador_de_bibliografias)
    incluir_roteador_de_dados(aplicacao, roteador_de_armazenamento)
    incluir_roteador_de_dados(aplicacao, roteador_de_painel_do_dia)
    incluir_roteador_de_dados(aplicacao, roteador_de_ciclo)
    incluir_roteador_de_dados(aplicacao, roteador_de_conteudo_institucional)
    incluir_roteador_de_dados(aplicacao, roteador_de_pontuacao)
    incluir_roteador_de_dados(aplicacao, roteador_de_solicitacoes_do_responsavel)
    incluir_roteador_de_dados(aplicacao, roteador_de_desafios_extras)
    incluir_roteador_de_dados(aplicacao, roteador_de_efetividade_do_apoio)
    incluir_roteador_de_dados(aplicacao, roteador_de_producoes)
    incluir_roteador_de_dados(aplicacao, roteador_de_assistente)
    incluir_roteador_de_dados(aplicacao, roteador_de_vinculo_do_guerreiro)
    incluir_roteador_de_dados(aplicacao, roteador_de_termos)
    incluir_roteador_de_dados(aplicacao, roteador_de_transparencia)
    incluir_roteador_de_dados(aplicacao, roteador_de_missoes_do_apoiador)
    incluir_roteador_de_dados(aplicacao, roteador_de_selos_do_apoiador)
    incluir_roteador_de_dados(aplicacao, roteador_de_favoritos)
    return aplicacao


@pytest.fixture
def cliente(app):
    return TestClient(app, raise_server_exceptions=False)


@pytest.fixture
def cliente_com_origem(app):
    """Um `TestClient` por origem simulada — o freio por origem agrupa por
    endereço de rede (`RN-01-45`), e testes precisam de origens distintas
    para provar que uma não compartilha o freio da outra."""

    def _criar(endereco: str = "203.0.113.10") -> TestClient:
        return TestClient(app, client=(endereco, 12345), raise_server_exceptions=False)

    return _criar


@pytest.fixture
def sobrescrever_configuracao(app, configuracao):
    """Troca a `Configuracao` injetada nas rotas de teste por uma cópia com
    os campos indicados alterados, sem tocar nos demais — usado para testar
    a cota e o freio com números pequenos, em vez de esperar o padrão do
    documento 03 §8 se esgotar de verdade."""

    def _sobrescrever(**mudancas) -> Configuracao:
        nova = configuracao.model_copy(update=mudancas)
        app.dependency_overrides[obter_configuracao] = lambda: nova
        return nova

    return _sobrescrever


@pytest.fixture
def criar_chave(sessao):
    """Emite uma chave vigente pronta para uso e devolve (chave_completa, registro)."""

    def _criar(
        aplicacao: str = "app-06-vitrine",
        ambiente: str = "desenvolvimento",
        situacao: SituacaoDaChave = SituacaoDaChave.vigente,
        natureza: NaturezaDaChave = NaturezaDaChave.do_projeto,
        prazo_de_apresentacao: datetime | None = None,
        url_apresentada: str | None = None,
        solicitacao_de_chave_id: uuid.UUID | None = None,
    ) -> tuple[str, ChaveDeAplicacao]:
        segredo = gerar_segredo()
        registro = ChaveDeAplicacao(
            aplicacao=aplicacao,
            ambiente=ambiente,
            natureza=natureza,
            resumo_do_segredo=calcular_resumo(segredo),
            situacao=situacao,
            prazo_de_apresentacao=prazo_de_apresentacao,
            url_apresentada=url_apresentada,
            solicitacao_de_chave_id=solicitacao_de_chave_id,
        )
        sessao.add(registro)
        sessao.commit()
        sessao.refresh(registro)
        chave_completa = montar_chave_completa(ambiente, str(registro.id), segredo)
        return chave_completa, registro

    return _criar


@pytest.fixture
def criar_solicitacao_de_chave(sessao, criar_persona):
    """Registra uma solicitação de chave e, por padrão, já a aprova — o
    estado de que a emissão (`RF-01-50`) precisa partir."""

    def _criar(
        situacao: SituacaoDaSolicitacao = SituacaoDaSolicitacao.aceita,
        solicitante: str = "Desenvolvedora de Tal",
        avaliado_por: Persona | None = None,
    ) -> SolicitacaoDeChave:
        solicitacao = registrar_solicitacao_de_chave(
            sessao,
            solicitante=solicitante,
            contato="dev@example.org",
            o_que_pretende_construir="Um painel comunitário.",
        )
        sessao.commit()

        if situacao in (SituacaoDaSolicitacao.aceita, SituacaoDaSolicitacao.recusada):
            admin = avaliado_por or criar_persona(Papel.admin)
            avaliar_solicitacao_de_chave(
                sessao, solicitacao, situacao=situacao, avaliado_por=admin, parecer="Aprovado."
            )
            sessao.commit()
        elif situacao == SituacaoDaSolicitacao.em_avaliacao:
            solicitacao.situacao = situacao
            sessao.commit()

        return solicitacao

    return _criar


@pytest.fixture
def criar_comunidade(sessao):
    def _criar(nome: str = "Comunidade de Teste") -> ComunidadeVirtual:
        comunidade = ComunidadeVirtual(
            nome=nome,
            localizacao="Bairro de teste",
            granularidade_maxima="bairro",
        )
        sessao.add(comunidade)
        sessao.commit()
        sessao.refresh(comunidade)
        return comunidade

    return _criar


@pytest.fixture
def criar_persona(sessao, criar_comunidade):
    def _criar(
        papel: Papel = Papel.admin,
        criada_por: Persona | None = None,
        comunidade: ComunidadeVirtual | None = None,
        avatar: str | None = None,
    ) -> Persona:
        persona = Persona(
            papel=papel,
            criada_por=criada_por.id if criada_por is not None else None,
            avatar=avatar,
        )
        sessao.add(persona)
        sessao.flush()

        if papel == Papel.guerreiro:
            if comunidade is None:
                comunidade = criar_comunidade()
            sessao.add(VinculoJogador(guerreiro_id=persona.id, comunidade_virtual_id=comunidade.id))
            sessao.flush()

        sessao.commit()
        sessao.refresh(persona)
        return persona

    return _criar


@pytest.fixture
def criar_vinculo_jogador(sessao):
    def _criar(
        guerreiro: Persona,
        comunidade: ComunidadeVirtual,
        data_fim: datetime | None = None,
        admin_responsavel: Persona | None = None,
    ) -> VinculoJogador:
        vinculo = VinculoJogador(
            guerreiro_id=guerreiro.id,
            comunidade_virtual_id=comunidade.id,
            data_fim=data_fim,
            admin_responsavel_id=admin_responsavel.id if admin_responsavel is not None else None,
        )
        sessao.add(vinculo)
        sessao.commit()
        sessao.refresh(vinculo)
        return vinculo

    return _criar


@pytest.fixture
def criar_vinculo_do_mestre(sessao):
    """O vínculo do **Mestre** com a comunidade — entidade própria, sem
    `data_fim`, aberta na vida real pelo agendamento da aula (`RF-02-30`).

    Esta fixture substitui o `criar_vinculo_do_mestre(mestre, …)` que a suíte
    usava antes: aquele gravava `VinculoJogador` com o `guerreiro_id` de um
    Mestre, por fora de `abrir_vinculo`, que recusa papel diverso de
    Guerreiro(a) — a suíte provava um estado que o núcleo recusa criar, e
    por isso ficava verde enquanto a produção saía vazia.
    """

    def _criar(mestre: Persona, comunidade: ComunidadeVirtual) -> VinculoDoMestre:
        vinculo = VinculoDoMestre(mestre_id=mestre.id, comunidade_virtual_id=comunidade.id)
        sessao.add(vinculo)
        sessao.commit()
        sessao.refresh(vinculo)
        return vinculo

    return _criar


@pytest.fixture
def criar_local(sessao):
    def _criar(
        comunidade: ComunidadeVirtual,
        nivel: NivelDoLocal = NivelDoLocal.comunidade,
        rotulo: str = "Local de teste",
        local_pai: Local | None = None,
    ) -> Local:
        local = Local(
            comunidade_virtual_id=comunidade.id,
            nivel=nivel,
            rotulo=rotulo,
            local_pai_id=local_pai.id if local_pai is not None else None,
        )
        sessao.add(local)
        sessao.commit()
        sessao.refresh(local)
        return local

    return _criar


@pytest.fixture
def criar_credencial(sessao, configuracao):
    def _criar(
        persona: Persona,
        tipo: TipoDeCredencial = TipoDeCredencial.login_social,
        identificador: str = "adulto-de-teste@example.org",
        senha: str | None = None,
        troca_pendente: bool = False,
        criada_por: Persona | None = None,
        ativa: bool = True,
    ) -> Credencial:
        credencial = Credencial(
            persona_id=persona.id,
            tipo=tipo,
            identificador=identificador,
            segredo=calcular_hash(senha, configuracao) if senha is not None else None,
            criada_por=criada_por.id if criada_por is not None else None,
            troca_pendente=troca_pendente,
            ativa=ativa,
        )
        sessao.add(credencial)
        sessao.commit()
        sessao.refresh(credencial)
        return credencial

    return _criar


@pytest.fixture
def criar_sessao_de_teste(sessao):
    def _criar(
        persona: Persona,
        origem: str = "app-03-gestao",
        como_autenticou: ComoAutenticou = ComoAutenticou.social,
        expira_em: datetime | None = None,
        encerrada_em: datetime | None = None,
    ) -> tuple[str, Sessao]:
        token = gerar_token()
        registro = Sessao(
            persona_id=persona.id,
            resumo_do_token=calcular_resumo_do_token(token),
            expira_em=expira_em or (datetime.now(UTC) + timedelta(hours=1)),
            origem=origem,
            como_autenticou=como_autenticou,
            encerrada_em=encerrada_em,
        )
        sessao.add(registro)
        sessao.commit()
        sessao.refresh(registro)
        return token, registro

    return _criar


@pytest.fixture
def criar_vinculo(sessao):
    def _criar(
        responsavel: Persona,
        guerreiro: Persona,
        grau_de_parentesco: str = "mãe",
        cadastrado_por: Persona | None = None,
        fim: datetime | None = None,
    ) -> VinculoResponsavel:
        autor = cadastrado_por or responsavel
        vinculo = VinculoResponsavel(
            responsavel_id=responsavel.id,
            guerreiro_id=guerreiro.id,
            grau_de_parentesco=grau_de_parentesco,
            fim=fim,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(vinculo)
        sessao.commit()
        sessao.refresh(vinculo)
        return vinculo

    return _criar


@pytest.fixture
def criar_consentimento(sessao):
    def _criar(
        responsavel: Persona,
        guerreiro: Persona,
        tipo: TipoDeConsentimento | str = TipoDeConsentimento.autorizacao_de_divulgacao,
        versao_do_termo: str = "1.0",
        decisao: DecisaoDeConsentimento = DecisaoDeConsentimento.concede,
        origem: OrigemDoConsentimento = OrigemDoConsentimento.propria,
        operado_por: Persona | None = None,
        testemunha: Persona | None = None,
        anexo: str | None = None,
    ) -> Consentimento:
        autor = operado_por or responsavel
        consentimento = Consentimento(
            responsavel_id=responsavel.id,
            guerreiro_id=guerreiro.id,
            tipo=tipo,
            versao_do_termo=versao_do_termo,
            decisao=decisao,
            origem=origem,
            testemunha_id=testemunha.id if testemunha is not None else None,
            anexo=anexo,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(consentimento)
        sessao.commit()
        sessao.refresh(consentimento)
        return consentimento

    return _criar


@pytest.fixture
def criar_termo(sessao):
    def _criar(
        tipo: TipoDeConsentimento = TipoDeConsentimento.autorizacao_de_divulgacao,
        versao: str = "2026-08",
        texto: str = "Texto de teste do termo.",
        vigente_desde: datetime | None = None,
    ) -> Termo:
        termo = Termo(
            tipo=tipo,
            versao=versao,
            texto=texto,
            vigente_desde=vigente_desde or (datetime.now(UTC) - timedelta(days=1)),
        )
        sessao.add(termo)
        sessao.commit()
        sessao.refresh(termo)
        return termo

    return _criar


@pytest.fixture
def criar_leitura_de_termo(sessao):
    def _criar(responsavel: Persona, versao: str) -> LeituraDeTermo:
        leitura = LeituraDeTermo(responsavel_id=responsavel.id, versao=versao)
        sessao.add(leitura)
        sessao.commit()
        sessao.refresh(leitura)
        return leitura

    return _criar


@pytest.fixture
def criar_nick(sessao):
    def _criar(persona: Persona, valor: str) -> Nick:
        registro = Nick(persona_id=persona.id, valor=valor)
        sessao.add(registro)
        sessao.commit()
        sessao.refresh(registro)
        return registro

    return _criar


@pytest.fixture
def conceder_consentimento_biometrico(criar_consentimento):
    """Atalho para o consentimento que `RN-01-17` exige antes da gravação do
    _template_ — mesma `tipo` que `nucleo.biometria.regra` usa na consulta."""

    def _conceder(responsavel: Persona, guerreiro: Persona, **kwargs) -> Consentimento:
        from nucleo.biometria.regra import TIPO_DE_CONSENTIMENTO_BIOMETRIA

        kwargs.setdefault("decisao", DecisaoDeConsentimento.concede)
        return criar_consentimento(
            responsavel, guerreiro, tipo=TIPO_DE_CONSENTIMENTO_BIOMETRIA, **kwargs
        )

    return _conceder


@pytest.fixture
def criar_poder(sessao):
    def _criar(
        autor: Persona,
        nome: str = "Poder de Teste",
        descricao: str = "Descrição de teste.",
        natureza: NaturezaDoPoder = NaturezaDoPoder.de_guerreiro,
        vigencia: VigenciaDoPoder = VigenciaDoPoder.vigente,
        ativo: bool = True,
        papel: PapelDoPoder | None = None,
    ) -> Poder:
        poder = Poder(
            nome=nome,
            descricao=descricao,
            natureza=natureza,
            vigencia=vigencia,
            papel=papel,
            ativo=ativo,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(poder)
        sessao.commit()
        sessao.refresh(poder)
        return poder

    return _criar


@pytest.fixture
def criar_poder_do_territorio(criar_poder):
    """Atalho para o poder que o crédito da coleta busca pelo papel
    (`RN-08-15`)."""

    def _criar(autor: Persona, nome: str = "Poder do Território") -> Poder:
        return criar_poder(autor, nome=nome, papel=PapelDoPoder.territorio)

    return _criar


@pytest.fixture
def criar_trilha(sessao, criar_poder):
    def _criar(
        autor: Persona,
        poder: Poder | None = None,
        nome: str = "Trilha de Teste",
        objetivo: str = "Objetivo de teste.",
        area_do_conhecimento: str = "Tecnologia",
        situacao: SituacaoDaTrilha = SituacaoDaTrilha.rascunho,
    ) -> Trilha:
        poder_da_trilha = poder or criar_poder(autor)
        trilha = Trilha(
            nome=nome,
            objetivo=objetivo,
            area_do_conhecimento=area_do_conhecimento,
            poder_id=poder_da_trilha.id,
            situacao=situacao,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(trilha)
        sessao.commit()
        sessao.refresh(trilha)
        return trilha

    return _criar


@pytest.fixture
def criar_culminancia(sessao):
    def _criar(
        trilha: Trilha,
        autor: Persona,
        descricao: str = "Um robô de sucata que resolva um problema do bairro.",
        modalidade: ModalidadeDaCulminancia = ModalidadeDaCulminancia.em_equipe,
        criterio_de_validacao: str = "Funciona e resolve o problema declarado.",
    ) -> Culminancia:
        culminancia = Culminancia(
            trilha_id=trilha.id,
            descricao=descricao,
            modalidade=modalidade,
            criterio_de_validacao=criterio_de_validacao,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(culminancia)
        sessao.commit()
        sessao.refresh(culminancia)
        return culminancia

    return _criar


@pytest.fixture
def criar_criacao_original(sessao):
    """Grava direto, sem passar por `entregar_criacao_original` — montar o
    registro é cenário do teste, não o que ele exercita (mesmo padrão de
    `adicionar_integrante`)."""

    def _criar(
        trilha: Trilha,
        autor: Persona,
        equipe: Equipe | None = None,
        guerreiro: Persona | None = None,
        tipo: TipoDeProducaoDaCriacaoOriginal = TipoDeProducaoDaCriacaoOriginal.texto,
        producao: str | None = "Produção de teste.",
        situacao: SituacaoDaCriacaoOriginal | None = None,
        validado_em: datetime | None = None,
    ) -> CriacaoOriginal:
        situacao_gravada = situacao or SituacaoDaCriacaoOriginal.validada
        if validado_em is None and situacao_gravada == SituacaoDaCriacaoOriginal.validada:
            validado_em = datetime.now(UTC)

        criacao = CriacaoOriginal(
            trilha_id=trilha.id,
            equipe_id=equipe.id if equipe is not None else None,
            guerreiro_id=guerreiro.id if guerreiro is not None else None,
            tipo=tipo,
            producao=producao,
            situacao=situacao_gravada,
            validado_em=validado_em,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(criacao)
        sessao.commit()
        sessao.refresh(criacao)
        return criacao

    return _criar


@pytest.fixture
def criar_missao(sessao):
    def _criar(
        trilha: Trilha,
        autor: Persona,
        titulo: str = "Missão de Teste",
        posicao: int = 1,
        nivel_de_dificuldade: int = 1,
        obrigatoria: bool = True,
        etapa_do_ciclo: EtapaDoCiclo = EtapaDoCiclo.desenvolvimento,
        e_sondagem: bool = False,
        cadencia_de_retomada: list[int] | None = None,
        desafio_pratico_forma_de_comprovacao: TipoDeProducaoDaCriacaoOriginal | None = None,
        desafio_pratico_criterio_de_aceite: str | None = None,
        desafio_pratico_titulo_curto: str | None = None,
        materiais: list[str] | None = None,
    ) -> Missao:
        missao = Missao(
            trilha_id=trilha.id,
            titulo=titulo,
            posicao=posicao,
            nivel_de_dificuldade=nivel_de_dificuldade,
            obrigatoria=obrigatoria,
            etapa_do_ciclo=etapa_do_ciclo,
            e_sondagem=e_sondagem,
            cadencia_de_retomada=cadencia_de_retomada,
            desafio_pratico_forma_de_comprovacao=desafio_pratico_forma_de_comprovacao,
            desafio_pratico_criterio_de_aceite=desafio_pratico_criterio_de_aceite,
            desafio_pratico_titulo_curto=desafio_pratico_titulo_curto,
            materiais=materiais or [],
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(missao)
        sessao.commit()
        sessao.refresh(missao)
        return missao

    return _criar


@pytest.fixture
def criar_atividade(sessao):
    def _criar(
        missao: Missao,
        autor: Persona,
        titulo: str = "Atividade de Teste",
        descricao: str | None = None,
        modalidade: ModalidadeDeAtividade = ModalidadeDeAtividade.individual,
        formato: FormatoDeAtividade = FormatoDeAtividade.presencial,
        natureza: str = "construcao",
        producao_esperada: str = "Produção de teste.",
        aula: Aula | None = None,
    ) -> Atividade:
        atividade = Atividade(
            missao_id=missao.id,
            titulo=titulo,
            descricao=descricao,
            modalidade=modalidade,
            formato=formato,
            natureza=natureza,
            producao_esperada=producao_esperada,
            aula_id=aula.id if aula is not None else None,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(atividade)
        sessao.commit()
        sessao.refresh(atividade)
        return atividade

    return _criar


@pytest.fixture
def criar_atividade_avulsa(sessao, criar_poder):
    def _criar(
        autor: Persona,
        poder: Poder | None = None,
        titulo: str = "Atividade Avulsa de Teste",
        descricao: str | None = None,
        modalidade: ModalidadeDeAtividade = ModalidadeDeAtividade.individual,
        formato: FormatoDeAtividade = FormatoDeAtividade.presencial,
        natureza: str = "construcao",
        producao_esperada: str = "Produção de teste.",
        aula: Aula | None = None,
    ) -> Atividade:
        poder_da_atividade = poder or criar_poder(autor)
        atividade = Atividade(
            missao_id=None,
            poder_id=poder_da_atividade.id,
            titulo=titulo,
            descricao=descricao,
            modalidade=modalidade,
            formato=formato,
            natureza=natureza,
            producao_esperada=producao_esperada,
            aula_id=aula.id if aula is not None else None,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(atividade)
        sessao.commit()
        sessao.refresh(atividade)
        return atividade

    return _criar


@pytest.fixture
def criar_conteudo_da_missao(sessao):
    def _criar(
        missao: Missao,
        autor: Persona,
        tipo: TipoDeConteudo = TipoDeConteudo.texto,
        ordem: int = 1,
        corpo: str | None = "Corpo de teste.",
        endereco: str | None = None,
        referencia: str | None = None,
        tamanho: int | None = None,
        autoria: AutoriaDoConteudo = AutoriaDoConteudo.propria,
        fonte: str | None = None,
    ) -> ConteudoDaMissao:
        conteudo = ConteudoDaMissao(
            missao_id=missao.id,
            ordem=ordem,
            tipo=tipo,
            corpo=corpo if tipo == TipoDeConteudo.texto else None,
            endereco=endereco if tipo == TipoDeConteudo.link_externo else None,
            referencia=referencia,
            tamanho=tamanho,
            autoria=autoria,
            fonte=fonte,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(conteudo)
        sessao.commit()
        sessao.refresh(conteudo)
        return conteudo

    return _criar


@pytest.fixture
def criar_bibliografia_da_missao(sessao):
    def _criar(
        missao: Missao,
        autor: Persona,
        titulo: str = "Robótica Educativa — Eletrônica",
        capitulo: str = "Capítulo 3 — Sensores",
        item_patrimonial: ItemPatrimonial | None = None,
    ) -> BibliografiaDaMissao:
        bibliografia = BibliografiaDaMissao(
            missao_id=missao.id,
            titulo=titulo,
            capitulo=capitulo,
            item_patrimonial_id=item_patrimonial.id if item_patrimonial is not None else None,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(bibliografia)
        sessao.commit()
        sessao.refresh(bibliografia)
        return bibliografia

    return _criar


@pytest.fixture
def criar_tipo_de_coleta(sessao):
    def _criar(
        autor: Persona,
        nome: str = "Temperatura",
        forma_de_registro: FormaDeRegistro = FormaDeRegistro.numero,
        unidade: str | None = "°C",
        faixa_minima: float | None = -10.0,
        faixa_maxima: float | None = 55.0,
        ativo: bool = True,
    ) -> TipoDeColeta:
        tipo = TipoDeColeta(
            nome=nome,
            forma_de_registro=forma_de_registro,
            unidade=unidade,
            faixa_minima=faixa_minima,
            faixa_maxima=faixa_maxima,
            ativo=ativo,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(tipo)
        sessao.commit()
        sessao.refresh(tipo)
        return tipo

    return _criar


@pytest.fixture
def criar_desafio_de_coleta(sessao, criar_tipo_de_coleta):
    def _criar(
        missao: Missao,
        autor: Persona,
        tipo: TipoDeColeta | None = None,
        cadencia: Cadencia = Cadencia.semanal,
        vigencia_inicio: datetime | None = None,
        vigencia_fim: datetime | None = None,
        granularidade_exigida: NivelDoLocal = NivelDoLocal.rua,
        registros_que_pontuam_por_periodo: int = 1,
    ) -> DesafioDeColeta:
        tipo_do_desafio = tipo or criar_tipo_de_coleta(autor)
        desafio = DesafioDeColeta(
            missao_id=missao.id,
            tipo_de_coleta_id=tipo_do_desafio.id,
            cadencia=cadencia,
            vigencia_inicio=vigencia_inicio or datetime(2026, 1, 1, tzinfo=UTC),
            vigencia_fim=vigencia_fim or datetime(2026, 12, 31, tzinfo=UTC),
            granularidade_exigida=granularidade_exigida,
            registros_que_pontuam_por_periodo=registros_que_pontuam_por_periodo,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(desafio)
        sessao.commit()
        sessao.refresh(desafio)
        return desafio

    return _criar


@pytest.fixture
def criar_serie_de_coleta(sessao):
    def _criar(
        coletor: Persona,
        desafio: DesafioDeColeta,
        local: Local,
        cadencia: Cadencia | None = None,
        estado: EstadoDaSerie = EstadoDaSerie.ativa,
        ultima_medicao_valida_em: datetime | None = None,
    ) -> SerieDeColeta:
        serie = SerieDeColeta(
            desafio_de_coleta_id=desafio.id,
            coletor_id=coletor.id,
            local_id=local.id,
            cadencia=cadencia or desafio.cadencia,
            estado=estado,
            ultima_medicao_valida_em=ultima_medicao_valida_em,
        )
        sessao.add(serie)
        sessao.commit()
        sessao.refresh(serie)
        return serie

    return _criar


@pytest.fixture
def criar_registro_de_coleta(sessao):
    def _criar(
        serie: SerieDeColeta,
        autor: Persona,
        comunidade_virtual_id: uuid.UUID,
        momento_do_fato: datetime | None = None,
        valor: float | None = 25.0,
        unidade: str | None = "°C",
        midia_referencia: str | None = None,
        origem: OrigemDoRegistro = OrigemDoRegistro.manual,
        situacao: SituacaoDoRegistro = SituacaoDoRegistro.valida,
        a_conferir: bool = False,
        pontos_creditados: int = 5,
    ) -> RegistroDeColeta:
        registro = RegistroDeColeta(
            serie_de_coleta_id=serie.id,
            valor=valor,
            unidade=unidade,
            midia_referencia=midia_referencia,
            origem=origem,
            situacao=situacao,
            a_conferir=a_conferir,
            comunidade_virtual_id=comunidade_virtual_id,
            pontos_creditados=pontos_creditados,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
            momento_do_fato=momento_do_fato or datetime.now(UTC),
        )
        sessao.add(registro)
        sessao.commit()
        sessao.refresh(registro)
        return registro

    return _criar


@pytest.fixture
def criar_ponto_de_apoio(sessao):
    def _criar(
        autor: Persona,
        comunidade: ComunidadeVirtual,
        nome: str = "Ponto de Apoio de Teste",
        responsavel: Persona | None = None,
    ) -> PontoDeApoio:
        ponto_de_apoio = PontoDeApoio(
            nome=nome,
            comunidade_virtual_id=comunidade.id,
            responsavel_id=responsavel.id if responsavel is not None else None,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(ponto_de_apoio)
        sessao.commit()
        sessao.refresh(ponto_de_apoio)
        return ponto_de_apoio

    return _criar


@pytest.fixture
def criar_tipo_de_recurso(sessao):
    def _criar(
        autor: Persona,
        nome: str = "Lanche",
        natureza: NaturezaDoRecurso = NaturezaDoRecurso.consumivel,
        unidade: str = "unidade",
        exige_comprovante: bool = False,
        finalidade: FinalidadeDoRecurso | str | None = FinalidadeDoRecurso.consumo_do_encontro,
    ) -> TipoDeRecurso:
        # O durável não tem finalidade (`RN-07-41`): a fábrica a descarta nele.
        tipo = TipoDeRecurso(
            nome=nome,
            natureza=natureza,
            unidade=unidade,
            exige_comprovante=exige_comprovante,
            finalidade=(
                None
                if natureza == NaturezaDoRecurso.duravel or finalidade is None
                else FinalidadeDoRecurso(finalidade)
            ),
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(tipo)
        sessao.commit()
        sessao.refresh(tipo)
        return tipo

    return _criar


@pytest.fixture
def criar_valor_de_referencia(sessao):
    def _criar(
        autor: Persona,
        tipo: TipoDeRecurso,
        valor_em_moedas: Decimal = Decimal("1.00"),
        vigencia_inicio: date | None = None,
        vigencia_fim: date | None = None,
    ) -> ValorDeReferencia:
        valor = ValorDeReferencia(
            tipo_de_recurso_id=tipo.id,
            valor_em_moedas=valor_em_moedas,
            vigencia_inicio=vigencia_inicio or date(2026, 1, 1),
            vigencia_fim=vigencia_fim,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(valor)
        sessao.commit()
        sessao.refresh(valor)
        return valor

    return _criar


@pytest.fixture
def criar_preco_de_referencia(sessao):
    def _criar(
        autor: Persona,
        tipo: TipoDeRecurso,
        preco_em_pontos_extras: int = 25,
        vigencia_inicio: date | None = None,
        vigencia_fim: date | None = None,
    ) -> PrecoDeReferencia:
        preco = PrecoDeReferencia(
            tipo_de_recurso_id=tipo.id,
            preco_em_pontos_extras=preco_em_pontos_extras,
            vigencia_inicio=vigencia_inicio or date(2026, 1, 1),
            vigencia_fim=vigencia_fim,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(preco)
        sessao.commit()
        sessao.refresh(preco)
        return preco

    return _criar


@pytest.fixture
def criar_item_de_catalogo_avulso(sessao):
    def _criar(
        autor: Persona,
        tipo: TipoDeRecurso,
        comunidade: ComunidadeVirtual,
        ponto_de_apoio: PontoDeApoio,
        nome: str = "Kit de Robótica",
        estoque: Decimal = Decimal("1"),
        origem_do_cadastro: OrigemDoCadastroDoItem = OrigemDoCadastroDoItem.mestre,
        situacao_de_homologacao: SituacaoDeHomologacao = SituacaoDeHomologacao.nao_se_aplica,
        homologacao_motivo: str | None = None,
        ativo: bool = False,
    ) -> ItemDeCatalogoAvulso:
        item = ItemDeCatalogoAvulso(
            nome=nome,
            tipo_de_recurso_id=tipo.id,
            estoque=estoque,
            comunidade_virtual_id=comunidade.id,
            ponto_de_apoio_id=ponto_de_apoio.id,
            origem_do_cadastro=origem_do_cadastro,
            situacao_de_homologacao=situacao_de_homologacao,
            homologacao_motivo=homologacao_motivo,
            ativo=ativo,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(item)
        sessao.commit()
        sessao.refresh(item)
        return item

    return _criar


@pytest.fixture
def criar_lancamento(sessao):
    def _criar(
        autor: Persona,
        tipo: TipoDeRecurso,
        ponto_de_apoio: PontoDeApoio,
        natureza: NaturezaDoLancamento = NaturezaDoLancamento.credito,
        quantidade: Decimal = Decimal("1.00"),
        valor_em_moedas: Decimal = Decimal("1.00"),
        lancamento_original: Lancamento | None = None,
        motivo_do_ajuste: str | None = None,
        aula: Aula | None = None,
        destinacao: DestinacaoDoAporte = DestinacaoDoAporte.lastro,
    ) -> Lancamento:
        lancamento = Lancamento(
            natureza=natureza,
            tipo_de_recurso_id=tipo.id,
            ponto_de_apoio_id=ponto_de_apoio.id,
            quantidade=quantidade,
            valor_em_moedas=valor_em_moedas,
            lancamento_original_id=(
                lancamento_original.id if lancamento_original is not None else None
            ),
            motivo_do_ajuste=motivo_do_ajuste,
            aula_id=aula.id if aula is not None else None,
            destinacao=destinacao,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(lancamento)
        sessao.commit()
        sessao.refresh(lancamento)
        return lancamento

    return _criar


@pytest.fixture
def criar_aporte(sessao):
    def _criar(
        autor: Persona,
        provedor: Persona,
        tipo: TipoDeRecurso,
        ponto_de_apoio: PontoDeApoio,
        lancamento: Lancamento,
        quantidade: Decimal = Decimal("1.00"),
        valor_em_moedas: Decimal = Decimal("1.00"),
        valor_de_origem: Decimal | None = None,
        forma: FormaDeAporte = FormaDeAporte.material,
        origem_do_registro: OrigemDoRegistroDoAporte = OrigemDoRegistroDoAporte.gestao,
        solicitacao_de_participacao: SolicitacaoDeParticipacao | None = None,
        ressarcivel: bool = False,
        situacao_de_ressarcimento: SituacaoDeRessarcimento = SituacaoDeRessarcimento.nao_se_aplica,
        periodo_apurado: date | None = None,
        admin_homologador: Persona | None = None,
        data_do_aporte: date | None = None,
        destinacao: DestinacaoDoAporte = DestinacaoDoAporte.lastro,
        aula: Aula | None = None,
    ) -> Aporte:
        aporte = Aporte(
            provedor_id=provedor.id,
            tipo_de_recurso_id=tipo.id,
            quantidade=quantidade,
            ponto_de_apoio_id=ponto_de_apoio.id,
            valor_em_moedas=valor_em_moedas,
            valor_de_origem=valor_de_origem,
            forma=forma,
            origem_do_registro=origem_do_registro,
            solicitacao_de_participacao_id=(
                solicitacao_de_participacao.id if solicitacao_de_participacao is not None else None
            ),
            ressarcivel=ressarcivel,
            situacao_de_ressarcimento=situacao_de_ressarcimento,
            periodo_apurado=periodo_apurado,
            admin_homologador_id=(admin_homologador.id if admin_homologador is not None else None),
            lancamento_id=lancamento.id,
            data_do_aporte=data_do_aporte or date(2026, 1, 1),
            destinacao=destinacao,
            aula_id=aula.id if aula is not None else None,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(aporte)
        sessao.commit()
        sessao.refresh(aporte)
        return aporte

    return _criar


@pytest.fixture
def criar_ressarcimento(sessao):
    def _criar(
        autor: Persona,
        aporte: Aporte,
        receita_destinada: Aporte,
        admin_pagador: Persona,
        valor_em_reais: Decimal = Decimal("10.00"),
        data: date | None = None,
        comprovante_referencia: str = "ressarcimentos/teste.pdf",
        comprovante_tipo: str = "application/pdf",
        comprovante_tamanho: int = 10,
    ) -> Ressarcimento:
        ressarcimento = Ressarcimento(
            aporte_id=aporte.id,
            receita_destinada_id=receita_destinada.id,
            valor_em_reais=valor_em_reais,
            admin_pagador_id=admin_pagador.id,
            data=data or date(2026, 1, 1),
            comprovante_referencia=comprovante_referencia,
            comprovante_tipo=comprovante_tipo,
            comprovante_tamanho=comprovante_tamanho,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(ressarcimento)
        sessao.commit()
        sessao.refresh(ressarcimento)
        return ressarcimento

    return _criar


def criar_aula_para_resultado(sessao, autor: Persona) -> Aula:
    """Aula mínima e independente, para o teste que só precisa satisfazer
    `Resultado.aula_id` e não exercita o agendamento em si — comunidade e
    ponto de apoio próprios, sem interferir no resto do cenário do teste.
    Função simples, não _fixture_: é chamada de dentro de helpers locais
    dos testes de pontuação, ponto extra e ODS, que não recebem as
    _fixtures_ do `conftest` diretamente (`RF-07-09`, `RF-02-35`).
    """
    comunidade = ComunidadeVirtual(
        nome="Comunidade de Resultado", localizacao="Bairro de teste", granularidade_maxima="bairro"
    )
    sessao.add(comunidade)
    sessao.flush()
    ponto_de_apoio = PontoDeApoio(
        nome="Ponto de Resultado",
        comunidade_virtual_id=comunidade.id,
        autor_id=autor.id,
        papel_do_autor=autor.papel.value,
    )
    sessao.add(ponto_de_apoio)
    sessao.flush()
    momento = datetime.now(UTC)
    aula = Aula(
        comunidade_virtual_id=comunidade.id,
        ponto_de_apoio_id=ponto_de_apoio.id,
        inicio_em=momento - timedelta(hours=1),
        fim_em=momento + timedelta(hours=1),
        autor_id=autor.id,
        papel_do_autor=autor.papel.value,
    )
    sessao.add(aula)
    sessao.flush()
    return aula


def atividade_para_o_pratico(
    sessao,
    missao: Missao,
    autor: Persona,
    titulo: str = "Monte o robô e mostre ao Mestre.",
    descricao: str | None = None,
    modalidade: ModalidadeDeAtividade = ModalidadeDeAtividade.individual,
    formato: FormatoDeAtividade = FormatoDeAtividade.presencial,
) -> Atividade:
    """A atividade da missão que o teste marca como prático (`RF-09-155`).
    Função simples, para os helpers locais que declaram o prático."""
    atividade = Atividade(
        missao_id=missao.id,
        titulo=titulo,
        descricao=descricao,
        modalidade=modalidade,
        formato=formato,
        natureza="construcao",
        producao_esperada="O robô montado.",
        autor_id=autor.id,
        papel_do_autor=autor.papel.value,
    )
    sessao.add(atividade)
    sessao.flush()
    return atividade


def aula_na_comunidade_do_guerreiro(sessao, guerreiro: Persona, autor: Persona) -> Aula:
    """A aula em andamento na comunidade do Guerreiro(a): é a aula de
    referência onde o julgamento da bancada lança o Resultado (`RN-09-71`)."""
    comunidade_id = guerreiro.vinculo_vigente.comunidade_virtual_id
    ponto_de_apoio = PontoDeApoio(
        nome="Ponto do julgamento",
        comunidade_virtual_id=comunidade_id,
        autor_id=autor.id,
        papel_do_autor=autor.papel.value,
    )
    sessao.add(ponto_de_apoio)
    sessao.flush()
    momento = datetime.now(UTC)
    aula = Aula(
        comunidade_virtual_id=comunidade_id,
        ponto_de_apoio_id=ponto_de_apoio.id,
        inicio_em=momento - timedelta(hours=1),
        fim_em=momento + timedelta(hours=1),
        autor_id=autor.id,
        papel_do_autor=autor.papel.value,
    )
    sessao.add(aula)
    sessao.flush()
    return aula


@pytest.fixture
def criar_aula(sessao, criar_persona, criar_ponto_de_apoio):
    def _criar(
        autor: Persona,
        comunidade: ComunidadeVirtual,
        ponto_de_apoio: PontoDeApoio | None = None,
        inicio_em: datetime | None = None,
        fim_em: datetime | None = None,
    ) -> Aula:
        agora = datetime.now(UTC)
        inicio = inicio_em or (agora - timedelta(hours=1))
        fim = fim_em or (agora + timedelta(hours=1))
        ponto = ponto_de_apoio or criar_ponto_de_apoio(autor, comunidade)
        aula = Aula(
            comunidade_virtual_id=comunidade.id,
            ponto_de_apoio_id=ponto.id,
            inicio_em=inicio,
            fim_em=fim,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(aula)
        sessao.commit()
        sessao.refresh(aula)
        return aula

    return _criar


@pytest.fixture
def criar_recurso_declarado_da_aula(sessao):
    def _criar(
        aula: Aula, tipo: TipoDeRecurso, quantidade: Decimal = Decimal("1.00")
    ) -> RecursoDeclaradoDaAula:
        declarado = RecursoDeclaradoDaAula(
            aula_id=aula.id, tipo_de_recurso_id=tipo.id, quantidade=quantidade
        )
        sessao.add(declarado)
        sessao.commit()
        sessao.refresh(declarado)
        return declarado

    return _criar


@pytest.fixture
def criar_reserva(sessao):
    def _criar(
        autor: Persona,
        aula: Aula | None,
        tipo: TipoDeRecurso,
        ponto_de_apoio: PontoDeApoio,
        quantidade: Decimal = Decimal("1.00"),
        estado: EstadoDaReserva = EstadoDaReserva.reservada,
        desafio: DesafioExtra | None = None,
    ) -> Reserva:
        reserva = Reserva(
            aula_id=aula.id if aula is not None else None,
            desafio_extra_id=desafio.id if desafio is not None else None,
            tipo_de_recurso_id=tipo.id,
            ponto_de_apoio_id=ponto_de_apoio.id,
            quantidade=quantidade,
            estado=estado,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(reserva)
        sessao.commit()
        sessao.refresh(reserva)
        return reserva

    return _criar


@pytest.fixture
def criar_item_patrimonial(sessao):
    def _criar(
        autor: Persona,
        ponto_de_apoio: PontoDeApoio,
        aporte_de_origem: Aporte | None = None,
        titulo: str = "Descobrindo o Mundo",
        numero_de_tombo: str = "0001",
        estado_de_conservacao: str = "novo",
    ) -> ItemPatrimonial:
        item = ItemPatrimonial(
            aporte_de_origem_id=aporte_de_origem.id if aporte_de_origem is not None else None,
            titulo=titulo,
            numero_de_tombo=numero_de_tombo,
            ponto_de_apoio_id=ponto_de_apoio.id,
            estado_de_conservacao=estado_de_conservacao,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(item)
        sessao.commit()
        sessao.refresh(item)
        return item

    return _criar


@pytest.fixture
def criar_anotacao_da_ficha_de_vida(sessao):
    def _criar(
        autor: Persona,
        item: ItemPatrimonial,
        teor: TeorDaAnotacao = TeorDaAnotacao.cuidado,
        estado_de_conservacao: str = "novo",
    ) -> AnotacaoDaFichaDeVida:
        anotacao = AnotacaoDaFichaDeVida(
            item_patrimonial_id=item.id,
            teor=teor,
            estado_de_conservacao=estado_de_conservacao,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(anotacao)
        sessao.commit()
        sessao.refresh(anotacao)
        return anotacao

    return _criar


@pytest.fixture
def criar_presenca(sessao):
    """A presença do encontro, gravada direto: formar equipe da aula passou
    a exigi-la (`RF-04-68`, `RN-04-40`), e montá-la é cenário do teste, não
    o que ele exercita."""

    def _criar(
        aula: Aula,
        guerreiro: Persona,
        confirmador: Persona | None = None,
        anulada: bool = False,
    ) -> Presenca:
        autor = confirmador or guerreiro
        presenca = Presenca(
            aula_id=aula.id,
            guerreiro_id=guerreiro.id,
            modo=(
                ModoDeComprovacao.confirmacao
                if confirmador is not None
                else ModoDeComprovacao.reconhecimento
            ),
            confirmador_id=confirmador.id if confirmador is not None else None,
            momento_do_fato=datetime.now(UTC),
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        if anulada:
            presenca.anulada_em = datetime.now(UTC)
            presenca.anulada_por_id = autor.id
            presenca.motivo_da_anulacao = "Registro por engano."
        sessao.add(presenca)
        sessao.commit()
        sessao.refresh(presenca)
        return presenca

    return _criar


@pytest.fixture
def criar_equipe(sessao):
    # `RN-04-39`: o nome é obrigatório e único na aula ou na trilha — sem
    # nome declarado, cada equipe do teste ganha "Equipe N", que não colide.
    contador = itertools.count(1)

    def _criar(
        criador: Persona,
        aula: Aula | None = None,
        trilha: Trilha | None = None,
        homologada: bool = False,
        homologado_por: Persona | None = None,
        nome: str | None = None,
    ) -> Equipe:
        equipe = Equipe(
            aula_id=aula.id if aula is not None else None,
            trilha_id=trilha.id if trilha is not None else None,
            nome=nome if nome is not None else f"Equipe {next(contador)}",
            autor_id=criador.id,
            papel_do_autor=criador.papel.value,
        )
        if homologada:
            equipe.homologado_por_id = (homologado_por or criador).id
            equipe.homologado_em = datetime.now(UTC)
        sessao.add(equipe)
        sessao.commit()
        sessao.refresh(equipe)
        sessao.add(IntegranteDaEquipe(equipe_id=equipe.id, persona_id=criador.id))
        sessao.commit()
        return equipe

    return _criar


@pytest.fixture
def adicionar_integrante(sessao):
    """Vincula direto, sem passar por `entrar_na_equipe`: montar uma equipe
    de vários integrantes é cenário do teste, não o que ele exercita."""

    def _adicionar(equipe: Equipe, persona: Persona) -> IntegranteDaEquipe:
        integrante = IntegranteDaEquipe(equipe_id=equipe.id, persona_id=persona.id)
        sessao.add(integrante)
        sessao.commit()
        sessao.refresh(integrante)
        return integrante

    return _adicionar


@pytest.fixture
def criar_template_biometrico(sessao, configuracao):
    def _criar(
        guerreiro: Persona,
        descritor: list[float] | None = None,
        criada_por: Persona | None = None,
        ativa: bool = True,
    ) -> Credencial:
        valor = descritor or [0.1 * (i + 1) for i in range(DIMENSAO_DE_TESTE_DO_DESCRITOR)]
        credencial = Credencial(
            persona_id=guerreiro.id,
            tipo=TipoDeCredencial.biometria,
            identificador=str(guerreiro.id),
            segredo=cifrar_descritor(valor, configuracao),
            criada_por=criada_por.id if criada_por is not None else None,
            ativa=ativa,
        )
        sessao.add(credencial)
        sessao.commit()
        sessao.refresh(credencial)
        return credencial

    return _criar


@pytest.fixture
def criar_credencial_de_dispositivo(sessao):
    """Emite direto pelo modelo — o mesmo par identificador e segredo que
    `emitir_credencial_de_dispositivo` produziria, sem passar pela posse da
    trilha, para testes que só precisam da credencial já existente."""

    def _criar(
        serie: SerieDeColeta,
        trilha: Trilha,
        identificador: str = "sensor-de-teste-01",
        criada_por: Persona | None = None,
        ativa: bool = True,
    ) -> tuple[Credencial, str]:
        segredo = gerar_segredo()
        credencial = Credencial(
            persona_id=serie.coletor_id,
            tipo=TipoDeCredencial.dispositivo,
            identificador=identificador,
            segredo=calcular_resumo(segredo),
            serie_de_coleta_id=serie.id,
            trilha_id=trilha.id,
            criada_por=criada_por.id if criada_por is not None else None,
            ativa=ativa,
        )
        sessao.add(credencial)
        sessao.commit()
        sessao.refresh(credencial)
        return credencial, segredo

    return _criar


@pytest.fixture
def criar_registro_de_auditoria(sessao):
    def _criar(
        autor: Persona,
        acao: str = "POST acao_de_teste",
        entidade_afetada: str = "acao_de_teste",
        origem: str = "app-06-vitrine",
        momento: datetime | None = None,
    ) -> Auditoria:
        registro = Auditoria(
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
            acao=acao,
            entidade_afetada=entidade_afetada,
            origem=origem,
        )
        if momento is not None:
            # `server_default` só se aplica quando a coluna não é informada
            # na inserção — a trilha é somente inserção, sem `UPDATE` depois.
            registro.momento = momento
        sessao.add(registro)
        sessao.commit()
        sessao.refresh(registro)
        return registro

    return _criar


@pytest.fixture
def fabrica_de_auditoria(conexao):
    """Sessionmaker do middleware de auditoria, para testes que precisam
    ver a gravação acontecer de verdade — o mesmo padrão de
    `nucleo.cli.obter_fabrica_de_sessao`, ligado à `conexao` do teste, para
    que o commit best-effort do middleware entre na mesma transação
    desfeita no teardown (design.md — Decisions 3)."""
    return sessionmaker(
        bind=conexao, expire_on_commit=False, join_transaction_mode="create_savepoint"
    )


@pytest.fixture
def criar_ponto_regular(sessao):
    def _criar(
        guerreiro: Persona,
        trilha: Trilha | None = None,
        total: int = 10,
        poder: Poder | None = None,
    ) -> PontoRegular:
        registro = PontoRegular(
            guerreiro_id=guerreiro.id,
            trilha_id=trilha.id if trilha is not None else None,
            poder_id=poder.id if poder is not None else None,
            total=total,
        )
        sessao.add(registro)
        sessao.commit()
        sessao.refresh(registro)
        return registro

    return _criar


@pytest.fixture
def criar_ponto_extra(sessao):
    def _criar(
        guerreiro: Persona, acumulado: int = 10, saldo_disponivel: int | None = None
    ) -> PontoExtra:
        registro = PontoExtra(
            guerreiro_id=guerreiro.id,
            acumulado=acumulado,
            saldo_disponivel=saldo_disponivel if saldo_disponivel is not None else acumulado,
        )
        sessao.add(registro)
        sessao.commit()
        sessao.refresh(registro)
        return registro

    return _criar


@pytest.fixture
def criar_troca(sessao):
    def _criar(
        autor: Persona,
        item: ItemDeCatalogoAvulso,
        guerreiro: Persona,
        aula: Aula,
        preco_cobrado: int = 20,
    ) -> Troca:
        troca = Troca(
            item_de_catalogo_avulso_id=item.id,
            guerreiro_id=guerreiro.id,
            preco_cobrado=preco_cobrado,
            aula_id=aula.id,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(troca)
        sessao.commit()
        sessao.refresh(troca)
        return troca

    return _criar


@pytest.fixture
def criar_recompensa_de_marco(sessao):
    def _criar(
        autor: Persona,
        trilha: Trilha,
        missao: Missao,
        tipo: TipoDeRecurso,
        quantidade: Decimal = Decimal("1"),
    ) -> RecompensaDeMarco:
        recompensa = RecompensaDeMarco(
            trilha_id=trilha.id,
            missao_id=missao.id,
            tipo_de_recurso_id=tipo.id,
            quantidade=quantidade,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(recompensa)
        sessao.commit()
        sessao.refresh(recompensa)
        return recompensa

    return _criar


@pytest.fixture
def criar_entrega_de_recompensa(sessao):
    def _criar(
        autor: Persona,
        recompensa: RecompensaDeMarco,
        guerreiro: Persona,
        ponto_de_apoio: PontoDeApoio,
        lancamento: Lancamento,
    ) -> EntregaDeRecompensa:
        entrega = EntregaDeRecompensa(
            recompensa_de_marco_id=recompensa.id,
            guerreiro_id=guerreiro.id,
            ponto_de_apoio_id=ponto_de_apoio.id,
            lancamento_id=lancamento.id,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(entrega)
        sessao.commit()
        sessao.refresh(entrega)
        return entrega

    return _criar


@pytest.fixture
def criar_nivel(sessao):
    def _criar(guerreiro: Persona, trilha: Trilha, valor: int = 1) -> Nivel:
        registro = Nivel(guerreiro_id=guerreiro.id, trilha_id=trilha.id, valor=valor)
        sessao.add(registro)
        sessao.commit()
        sessao.refresh(registro)
        return registro

    return _criar


@pytest.fixture
def criar_inscricao_na_trilha(sessao):
    def _criar(guerreiro: Persona, trilha: Trilha) -> InscricaoNaTrilha:
        registro = InscricaoNaTrilha(guerreiro_id=guerreiro.id, trilha_id=trilha.id)
        sessao.add(registro)
        sessao.commit()
        sessao.refresh(registro)
        return registro

    return _criar


@pytest.fixture
def criar_desbloqueio_da_missao(sessao):
    def _criar(
        guerreiro: Persona,
        missao: Missao,
        cumpriu: bool | None = True,
        julgado_por: Persona | None = None,
        publicavel: bool | None = None,
        julgado_em: datetime | None = None,
        comprovacao: str | None = None,
        comprovacao_referencia: str | None = None,
        comprovacao_tipo_do_arquivo: str | None = None,
        entrega_presencial: bool | None = None,
    ) -> DesbloqueioDaMissao:
        desbloqueio = DesbloqueioDaMissao(
            guerreiro_id=guerreiro.id,
            missao_id=missao.id,
            cumpriu=cumpriu,
            julgado_por_id=julgado_por.id if julgado_por is not None else None,
            publicavel=publicavel,
            julgado_em=julgado_em,
            comprovacao=comprovacao,
            comprovacao_referencia=comprovacao_referencia,
            comprovacao_tipo_do_arquivo=comprovacao_tipo_do_arquivo,
            entrega_presencial=entrega_presencial,
        )
        sessao.add(desbloqueio)
        sessao.commit()
        sessao.refresh(desbloqueio)
        return desbloqueio

    return _criar


@pytest.fixture
def criar_desafio_extra(sessao):
    def _criar(
        proponente: Persona,
        trilha: Trilha,
        tipo: TipoDeRecurso,
        ponto_de_apoio: PontoDeApoio,
        missao: Missao | None = None,
        modalidade: Modalidade = Modalidade.aberto,
        nick_do_destinatario: str | None = None,
        justificativa_do_vinculo: str | None = None,
        quantidade_disponivel: int = 5,
        criterio_de_atribuicao: str = "Quem entregar primeiro.",
        pontos_extras: int = 5,
        formato: FormatoDoDesafioExtra = FormatoDoDesafioExtra.on_line,
        custeio: CusteioDoDesafioExtra = CusteioDoDesafioExtra.saldo_de_recurso,
        aporte: Aporte | None = None,
        vigencia_inicio: date | None = None,
        vigencia_fim: date | None = None,
        situacao: SituacaoDoDesafioExtra = SituacaoDoDesafioExtra.em_validacao_do_mestre,
        motivo_da_recusa: str | None = None,
        admin_encerrador: Persona | None = None,
        encerrado_em: datetime | None = None,
        mestre_validador: Persona | None = None,
        parecer_do_mestre: str | None = None,
    ) -> DesafioExtra:
        desafio = DesafioExtra(
            trilha_id=trilha.id,
            missao_id=missao.id if missao is not None else None,
            modalidade=modalidade,
            nick_do_destinatario=nick_do_destinatario,
            justificativa_do_vinculo=justificativa_do_vinculo,
            tipo_de_recurso_id=tipo.id,
            ponto_de_apoio_id=ponto_de_apoio.id,
            quantidade_disponivel=quantidade_disponivel,
            criterio_de_atribuicao=criterio_de_atribuicao,
            pontos_extras=pontos_extras,
            formato=formato,
            custeio=custeio,
            aporte_id=aporte.id if aporte is not None else None,
            vigencia_inicio=vigencia_inicio or date(2026, 1, 1),
            vigencia_fim=vigencia_fim or date(2026, 12, 31),
            situacao=situacao,
            motivo_da_recusa=motivo_da_recusa,
            admin_encerrador_id=admin_encerrador.id if admin_encerrador is not None else None,
            encerrado_em=encerrado_em,
            mestre_validador_id=mestre_validador.id if mestre_validador is not None else None,
            parecer_do_mestre=parecer_do_mestre,
            autor_id=proponente.id,
            papel_do_autor=proponente.papel.value,
        )
        sessao.add(desafio)
        sessao.commit()
        sessao.refresh(desafio)
        return desafio

    return _criar


@pytest.fixture
def criar_badge(sessao):
    def _criar(
        guerreiro: Persona,
        trilha: Trilha | None = None,
        poder: Poder | None = None,
        tipo: TipoDeBadge = TipoDeBadge.de_nivel,
    ) -> Badge:
        registro = Badge(
            guerreiro_id=guerreiro.id,
            trilha_id=trilha.id if trilha is not None else None,
            poder_id=poder.id if poder is not None else None,
            tipo=tipo,
        )
        sessao.add(registro)
        sessao.commit()
        sessao.refresh(registro)
        return registro

    return _criar


@pytest.fixture
def guerreiro_publico(criar_persona, criar_nick, criar_vinculo, criar_consentimento):
    """Guerreiro(a) com nick e autorização de divulgação vigente — o cenário
    comum a toda rota de leitura pública desta fatia."""

    def _criar(
        nick: str = "guerreira-de-teste", avatar: str | None = "avatar-de-teste"
    ) -> tuple[Persona, str]:
        guerreiro = criar_persona(Papel.guerreiro, avatar=avatar)
        criar_nick(guerreiro, nick)
        admin = criar_persona(Papel.admin)
        responsavel = criar_persona(Papel.responsavel, criada_por=admin)
        criar_vinculo(responsavel, guerreiro, cadastrado_por=admin)
        criar_consentimento(
            responsavel,
            guerreiro,
            tipo=TipoDeConsentimento.autorizacao_de_divulgacao,
            decisao=DecisaoDeConsentimento.concede,
        )
        return guerreiro, nick

    return _criar


@pytest.fixture
def criar_medicao_do_limiar(sessao):
    """A medição que dá limiar a um ponto de apoio (`RF-01-73`, `RN-04-35`).
    Sem uma destas, a comparação por nick e imagem recusa — e é essa recusa
    que o `RN-01-56` funde com as demais."""

    def _criar(
        ponto_de_apoio: PontoDeApoio,
        autor: Persona,
        limiar: float = 8.0,
        distancias_do_piso: list[float] | None = None,
        distancias_do_teto: list[float] | None = None,
        pessoas_no_teto: int = 2,
    ) -> MedicaoDoLimiar:
        medicao = MedicaoDoLimiar(
            ponto_de_apoio_id=ponto_de_apoio.id,
            limiar=limiar,
            distancias_do_piso=distancias_do_piso or [4.0] * 8,
            distancias_do_teto=distancias_do_teto or [12.0] * 8,
            pessoas_no_teto=pessoas_no_teto,
            autor_id=autor.id,
            papel_do_autor=autor.papel.value,
        )
        sessao.add(medicao)
        sessao.commit()
        sessao.refresh(medicao)
        return medicao

    return _criar


@dataclass(frozen=True)
class CenarioDeEntrada:
    """O que a entrada por nick e imagem exige desde que o limiar passou a ser
    dado do ponto de apoio: aula vigente, no ponto de apoio medido, da
    comunidade do vínculo do Guerreiro(a) (`RF-01-73`, design — decisão 3)."""

    admin: Persona
    comunidade: ComunidadeVirtual
    ponto_de_apoio: PontoDeApoio
    aula: Aula
    medicao: MedicaoDoLimiar | None


@pytest.fixture
def montar_cenario_de_entrada(
    sessao,
    criar_persona,
    criar_comunidade,
    criar_ponto_de_apoio,
    criar_aula,
    criar_medicao_do_limiar,
):
    contador = itertools.count(1)

    def _montar(
        guerreiro: Persona | None = None,
        limiar: float | None = 8.0,
        comunidade: ComunidadeVirtual | None = None,
        vigente: bool = True,
    ):
        # `comunidade` reaproveitada monta um **segundo ponto de apoio no
        # mesmo bairro** — o caso que o limiar por ponto de apoio existe para
        # atender, e o único possível: o Guerreiro(a) tem um vínculo vigente
        # só (documento 99 §6 invariante 4).
        numero = next(contador)
        # A aula acontece na comunidade do próprio Guerreiro(a) — é o laço que
        # a comparação exige (`RF-01-73`), e o vínculo dele já nasce com
        # `criar_persona`. Comunidade só se cria quando não há Guerreiro(a).
        if comunidade is None:
            vinculo = guerreiro.vinculo_vigente if guerreiro is not None else None
            comunidade = (
                sessao.get(ComunidadeVirtual, vinculo.comunidade_virtual_id)
                if vinculo is not None
                else criar_comunidade(f"Comunidade do cenário {numero}")
            )
        admin = criar_persona(Papel.admin)
        ponto = criar_ponto_de_apoio(admin, comunidade, nome=f"Ponto de apoio {numero}")
        ontem = datetime.now(UTC) - timedelta(days=1)
        aula = criar_aula(
            admin,
            comunidade,
            ponto_de_apoio=ponto,
            inicio_em=None if vigente else ontem,
            fim_em=None if vigente else ontem + timedelta(hours=2),
        )
        medicao = (
            criar_medicao_do_limiar(ponto, admin, limiar=limiar) if limiar is not None else None
        )
        return CenarioDeEntrada(
            admin=admin,
            comunidade=comunidade,
            ponto_de_apoio=ponto,
            aula=aula,
            medicao=medicao,
        )

    return _montar


@pytest.fixture
def cenario(  # o cuidado com o bem recebido (`RF-01-84` a `RF-01-87`)
    sessao,
    criar_chave,
    criar_comunidade,
    criar_persona,
    criar_vinculo_do_mestre,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    criar_tipo_de_recurso,
    criar_recompensa_de_marco,
    criar_entrega_de_recompensa,
    criar_ponto_de_apoio,
    criar_lancamento,
    criar_desbloqueio_da_missao,
    criar_aula,
    criar_presenca,
):
    """Uma trilha cuja missão 1 entrega o kit e a missão 2 tem o prático que o
    apresenta, já aprovado; um livro entregue sem prático declarante; uma aula
    da comunidade com o Guerreiro(a) presente."""
    comunidade = criar_comunidade()
    mestre = criar_persona(Papel.mestre)
    criar_vinculo_do_mestre(mestre, comunidade)
    guerreiro = criar_persona(Papel.guerreiro, comunidade=comunidade)
    trilha = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    sondagem = criar_missao(trilha, mestre, posicao=1)
    montagem = criar_missao(
        trilha,
        mestre,
        posicao=2,
        desafio_pratico_criterio_de_aceite="Só o kit, sem rosto.",
        desafio_pratico_titulo_curto="Robô montado",
    )
    tipo_kit = criar_tipo_de_recurso(mestre, nome="Kit MDF do robô")
    tipo_livro = criar_tipo_de_recurso(mestre, nome="Livro de apoio")
    kit = criar_recompensa_de_marco(mestre, trilha, sondagem, tipo_kit)
    livro = criar_recompensa_de_marco(mestre, trilha, sondagem, tipo_livro)
    montagem.tipo_do_desafio_de_desbloqueio = TipoDeDesafioDeDesbloqueio.pratico
    montagem.desafio_pratico_kit_id = kit.id
    sessao.commit()

    ponto = criar_ponto_de_apoio(mestre, comunidade)
    entrega_do_kit = criar_entrega_de_recompensa(
        mestre, kit, guerreiro, ponto, criar_lancamento(mestre, tipo_kit, ponto)
    )
    entrega_do_livro = criar_entrega_de_recompensa(
        mestre, livro, guerreiro, ponto, criar_lancamento(mestre, tipo_livro, ponto)
    )
    desbloqueio = criar_desbloqueio_da_missao(
        guerreiro,
        montagem,
        cumpriu=True,
        julgado_por=mestre,
        julgado_em=datetime.now(UTC),
        comprovacao_referencia="desbloqueios-praticos/x/comprovacao",
        comprovacao_tipo_do_arquivo="image/png",
    )
    aula = criar_aula(mestre, comunidade, ponto_de_apoio=ponto)
    criar_presenca(aula, guerreiro)

    chave, _ = criar_chave()

    def cabecalhos(persona):
        token, _ = criar_sessao_de_teste(persona)
        return {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}

    return SimpleNamespace(
        comunidade=comunidade,
        mestre=mestre,
        guerreiro=guerreiro,
        trilha=trilha,
        montagem=montagem,
        kit=kit,
        entrega_do_kit=entrega_do_kit,
        entrega_do_livro=entrega_do_livro,
        desbloqueio=desbloqueio,
        aula=aula,
        ponto=ponto,
        chave=chave,
        cabecalhos=cabecalhos,
        do_guerreiro=cabecalhos(guerreiro),
        do_mestre=cabecalhos(mestre),
    )
