"""`GET /v1/desafios-de-coleta/{id}/series` — as séries do desafio vistas pelo
Mestre autor e pelo Admin (`RF-09-154`, `RN-01-53`)."""

import uuid
from datetime import UTC, datetime

import pytest

from nucleo.comunidades.modelo import VinculoJogador
from nucleo.locais.modelo import NivelDoLocal
from nucleo.personas.modelo import Nick, Papel

INICIO = "2026-01-01T00:00:00-03:00"
FIM = "2026-12-31T00:00:00-03:00"


@pytest.fixture
def cenario(
    sessao,
    cliente,
    criar_chave,
    criar_persona,
    criar_comunidade,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    criar_tipo_de_coleta,
    criar_desafio_de_coleta,
    criar_local,
    criar_poder_do_territorio,
):
    """Desafio do Mestre autor com duas séries abertas por dois Guerreiros e
    Guerreiras; a primeira já tem sensor com credencial ativa."""
    chave, _ = criar_chave()
    admin = criar_persona(Papel.admin)
    criar_poder_do_territorio(admin)
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    tipo = criar_tipo_de_coleta(admin)
    desafio = criar_desafio_de_coleta(
        missao,
        mestre,
        tipo=tipo,
        granularidade_exigida=NivelDoLocal.bairro,
        vigencia_inicio=INICIO,
        vigencia_fim=FIM,
    )
    comunidade = criar_comunidade()
    raiz = criar_local(comunidade, nivel=NivelDoLocal.comunidade, rotulo="Território")
    local = criar_local(comunidade, nivel=NivelDoLocal.bairro, rotulo="Praça", local_pai=raiz)

    series = []
    for nick in ("zeferina", "dandara"):
        guerreiro = criar_persona(Papel.guerreiro, comunidade=comunidade)
        vinculo = sessao.query(VinculoJogador).filter_by(guerreiro_id=guerreiro.id).one()
        vinculo.data_inicio = datetime(2025, 1, 1, tzinfo=UTC)
        sessao.add(Nick(persona_id=guerreiro.id, valor=nick))
        sessao.commit()
        token, _ = criar_sessao_de_teste(guerreiro)
        resposta = cliente.post(
            "/v1/series-de-coleta",
            json={"desafio_de_coleta_id": str(desafio.id), "local_id": str(local.id)},
            headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
        )
        assert resposta.status_code == 201
        series.append(resposta.json()["id"])

    token_mestre, _ = criar_sessao_de_teste(mestre)
    emitida = cliente.post(
        "/v1/credenciais/dispositivo",
        json={
            "serie_de_coleta_id": series[0],
            "identificador": "sensor-01",
            "trilha_id": str(trilha.id),
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token_mestre}"},
    )
    assert emitida.status_code == 201

    return {
        "chave": chave,
        "desafio": desafio,
        "series": series,
        "token_mestre": token_mestre,
        "token_admin": criar_sessao_de_teste(admin)[0],
        "token_outro_mestre": criar_sessao_de_teste(criar_persona(Papel.mestre))[0],
        "token_guerreiro": token,
    }


def _consultar(cliente, cenario, token, desafio_id=None, **parametros):
    return cliente.get(
        f"/v1/desafios-de-coleta/{desafio_id or cenario['desafio'].id}/series",
        params=parametros,
        headers={"X-Chave-Aplicacao": cenario["chave"], "Authorization": f"Bearer {token}"},
    )


def test_mestre_autor_ve_as_series_com_nick_local_estado_e_sensor(cliente, cenario):
    resposta = _consultar(cliente, cenario, cenario["token_mestre"])

    assert resposta.status_code == 200
    itens = resposta.json()["itens"]
    assert [item["id"] for item in itens] == cenario["series"]
    assert [item["nick_do_coletor"] for item in itens] == ["zeferina", "dandara"]
    assert {item["rotulo_do_local"] for item in itens} == {"Praça"}
    assert {item["estado"] for item in itens} == {"ativa"}
    assert all(item["aberta_em"] for item in itens)
    # A série com sensor vem marcada, sem o identificador nem o id da credencial.
    assert [item["tem_credencial_ativa"] for item in itens] == [True, False]
    assert "sensor-01" not in resposta.text


def test_admin_tambem_lista_as_series(cliente, cenario):
    resposta = _consultar(cliente, cenario, cenario["token_admin"])

    assert resposta.status_code == 200
    assert len(resposta.json()["itens"]) == 2


@pytest.mark.parametrize("quem", ["token_outro_mestre", "token_guerreiro"])
def test_outro_mestre_e_guerreiro_recebem_403(cliente, cenario, quem):
    resposta = _consultar(cliente, cenario, cenario[quem])

    assert resposta.status_code == 403
    assert "itens" not in resposta.json()


def test_desafio_inexistente_e_404(cliente, cenario):
    resposta = _consultar(cliente, cenario, cenario["token_mestre"], desafio_id=uuid.uuid4())

    assert resposta.status_code == 404


def test_paginacao_por_cursor(cliente, cenario):
    primeira = _consultar(cliente, cenario, cenario["token_mestre"], tamanho=1).json()
    segunda = _consultar(
        cliente, cenario, cenario["token_mestre"], tamanho=1, cursor=primeira["proximo_cursor"]
    ).json()

    assert [item["id"] for item in primeira["itens"]] == cenario["series"][:1]
    assert [item["id"] for item in segunda["itens"]] == cenario["series"][1:]
    assert segunda["proximo_cursor"] is None
