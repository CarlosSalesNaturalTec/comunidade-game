"""Leitura do histórico de pontuação (`RF-01-89`, `RN-01-68`)."""

from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy import text

from nucleo.aulas.modelo import ModoDeComprovacao
from nucleo.aulas.regra import registrar_presenca
from nucleo.historico_de_pontuacao.modelo import LancamentoDePontuacao, OrigemDoLancamento
from nucleo.ocorrencias_de_conduta.regra import lancar_ocorrencia_de_conduta
from nucleo.personas.modelo import Papel
from nucleo.ponto_extra.regra import creditar_ponto_extra, debitar_ponto_extra
from nucleo.pontuacao.regra import creditar_ponto_regular
from nucleo.resultados.modelo import DesfechoDoResultado
from nucleo.resultados.regra import registrar_resultado
from nucleo.tempo import agora

MOMENTO_DO_FATO = datetime(2026, 8, 1, 10, 0, tzinfo=UTC)


@pytest.fixture
def cenario(
    sessao,
    criar_chave,
    criar_persona,
    criar_comunidade,
    criar_vinculo_do_mestre,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    criar_atividade,
    criar_aula,
):
    chave, _ = criar_chave()
    admin = criar_persona(Papel.admin)
    comunidade = criar_comunidade("Comunidade do Mestre")
    mestre = criar_persona(Papel.mestre, criada_por=admin)
    criar_vinculo_do_mestre(mestre, comunidade)
    guerreiro = criar_persona(Papel.guerreiro, comunidade=comunidade)
    trilha = criar_trilha(mestre, nome="Robótica")
    atividade = criar_atividade(criar_missao(trilha, mestre), mestre)
    aula = criar_aula(mestre, comunidade)

    creditar_ponto_regular(
        sessao,
        guerreiro_id=guerreiro.id,
        trilha_id=trilha.id,
        valor=20,
        origem=OrigemDoLancamento.resultado,
        referencia_id=None,
        detalhe="Primeira atividade",
    )
    sessao.commit()
    creditar_ponto_extra(
        sessao,
        guerreiro_id=guerreiro.id,
        valor=30,
        origem=OrigemDoLancamento.presenca,
        referencia_id=None,
    )
    sessao.commit()
    debitar_ponto_extra(
        sessao,
        guerreiro_id=guerreiro.id,
        valor=25,
        origem=OrigemDoLancamento.troca,
        referencia_id=None,
        detalhe="Camiseta",
    )
    sessao.commit()
    ocorrencia = lancar_ocorrencia_de_conduta(
        sessao,
        operador=mestre,
        aula=aula,
        atividade=atividade,
        guerreiro_id=guerreiro.id,
        motivo="Desrespeitou um colega.",
        momento_do_fato=MOMENTO_DO_FATO,
    )
    sessao.commit()

    def cabecalhos(persona):
        token, _ = criar_sessao_de_teste(persona)
        return {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}

    return {
        "admin": admin,
        "mestre": mestre,
        "guerreiro": guerreiro,
        "trilha": trilha,
        "atividade": atividade,
        "aula": aula,
        "ocorrencia": ocorrencia,
        "comunidade": comunidade,
        "cabecalhos": cabecalhos,
    }


def _rota(guerreiro):
    return f"/v1/guerreiros/{guerreiro.id}/historico-de-pontuacao"


def test_mestre_do_vinculo_le_o_historico_com_os_saldos(cliente, cenario):
    resposta = cliente.get(
        _rota(cenario["guerreiro"]), headers=cenario["cabecalhos"](cenario["mestre"])
    )
    assert resposta.status_code == 200
    corpo = resposta.json()

    assert corpo["saldos"]["extra"] == {"acumulado": 30, "saldo_disponivel": 5}
    (regular,) = corpo["saldos"]["regular"]
    assert (regular["nome"], regular["total"]) == ("Robótica", 15)

    # A ocorrência tem fato em 01/08: vem por último, pela data do fato.
    origens = [item["origem"] for item in corpo["itens"]]
    assert origens == ["troca", "presenca", "resultado", "ocorrencia_de_conduta"]
    troca, _, resultado, conduta = corpo["itens"]
    assert conduta["valor"] == -5
    assert conduta["motivo"] == "Desrespeitou um colega."
    assert conduta["nome_da_trilha_ou_poder"] == "Robótica"
    assert (troca["valor"], troca["valor_no_acumulado"], troca["detalhe"]) == (-25, 0, "Camiseta")
    assert resultado["detalhe"] == "Primeira atividade"


def test_motivo_apagado_nao_apaga_o_lancamento(cliente, conexao, cenario):
    conexao.execute(
        text("UPDATE ocorrencia_de_conduta SET motivo = NULL, encerrada_em = now() WHERE id = :id"),
        {"id": str(cenario["ocorrencia"].id)},
    )
    resposta = cliente.get(
        _rota(cenario["guerreiro"]), headers=cenario["cabecalhos"](cenario["admin"])
    )
    conduta = resposta.json()["itens"][-1]
    assert conduta["origem"] == "ocorrencia_de_conduta"
    assert conduta["valor"] == -5
    assert conduta["motivo"] is None


def test_paginacao_do_mais_recente_ao_mais_antigo(cliente, cenario):
    cabecalhos = cenario["cabecalhos"](cenario["admin"])
    primeira = cliente.get(_rota(cenario["guerreiro"]), params={"tamanho": 3}, headers=cabecalhos)
    assert primeira.status_code == 200
    assert len(primeira.json()["itens"]) == 3
    cursor = primeira.json()["proximo_cursor"]
    assert cursor

    segunda = cliente.get(
        _rota(cenario["guerreiro"]), params={"tamanho": 3, "cursor": cursor}, headers=cabecalhos
    ).json()
    assert [item["origem"] for item in segunda["itens"]] == ["ocorrencia_de_conduta"]
    assert segunda["proximo_cursor"] is None
    assert segunda["saldos"]["extra"]["saldo_disponivel"] == 5


def test_guerreiro_le_o_proprio_historico_sem_identificador(cliente, cenario):
    resposta = cliente.get(
        "/v1/eu/historico-de-pontuacao", headers=cenario["cabecalhos"](cenario["guerreiro"])
    )
    assert resposta.status_code == 200
    corpo = resposta.json()
    assert len(corpo["itens"]) == 4
    assert corpo["itens"][-1]["motivo"] == "Desrespeitou um colega."


def test_guerreiro_sem_pontuacao_tem_historico_vazio(cliente, cenario, criar_persona):
    novato = criar_persona(Papel.guerreiro, comunidade=cenario["comunidade"])
    resposta = cliente.get("/v1/eu/historico-de-pontuacao", headers=cenario["cabecalhos"](novato))
    assert resposta.status_code == 200
    assert resposta.json() == {
        "saldos": {"regular": [], "extra": {"acumulado": 0, "saldo_disponivel": 0}},
        "itens": [],
        "proximo_cursor": None,
    }


def test_adulto_nao_usa_a_rota_do_proprio(cliente, cenario):
    resposta = cliente.get(
        "/v1/eu/historico-de-pontuacao", headers=cenario["cabecalhos"](cenario["mestre"])
    )
    assert resposta.status_code == 403


def test_mestre_de_outra_comunidade_e_recusado(
    cliente, cenario, criar_persona, criar_comunidade, criar_vinculo_do_mestre
):
    outro = criar_persona(Papel.mestre, criada_por=cenario["admin"])
    criar_vinculo_do_mestre(outro, criar_comunidade("Outra"))
    resposta = cliente.get(_rota(cenario["guerreiro"]), headers=cenario["cabecalhos"](outro))
    assert resposta.status_code == 403
    assert "itens" not in resposta.json()


@pytest.mark.parametrize("papel", [Papel.guerreiro, Papel.responsavel, Papel.apoiador])
def test_demais_papeis_sao_recusados_na_rota_com_identificador(
    cliente, cenario, criar_persona, papel
):
    if papel == Papel.guerreiro:
        persona = criar_persona(papel, comunidade=cenario["comunidade"])
    else:
        persona = criar_persona(papel, criada_por=cenario["admin"])
    resposta = cliente.get(_rota(cenario["guerreiro"]), headers=cenario["cabecalhos"](persona))
    assert resposta.status_code == 403


def test_saldo_extra_segue_fora_da_rota_do_guerreiro_para_adultos(cliente, cenario):
    for adulto in (cenario["mestre"], cenario["admin"]):
        resposta = cliente.get("/v1/eu/pontos-extras", headers=cenario["cabecalhos"](adulto))
        assert resposta.status_code == 403


# Histórico pela data do fato (`RF-01-88`, `RF-01-89`, PRD-01 §9).


def _lancamentos(sessao, guerreiro, origem):
    return (
        sessao.query(LancamentoDePontuacao)
        .filter_by(guerreiro_id=guerreiro.id, origem=origem)
        .all()
    )


def test_resultado_lancado_depois_guarda_a_data_do_fato(
    cliente, sessao, cenario, criar_inscricao_na_trilha
):
    fato = agora() - timedelta(days=32)
    criar_inscricao_na_trilha(cenario["guerreiro"], cenario["trilha"])
    resultado = registrar_resultado(
        sessao,
        operador=cenario["mestre"],
        aula=cenario["aula"],
        guerreiro_id=cenario["guerreiro"].id,
        atividade=cenario["atividade"],
        momento_do_fato=fato,
        producao="Desenho com LEDs.",
        desfecho=DesfechoDoResultado.realizada_com_merito,
    )
    sessao.commit()

    lancamentos = [
        lancamento
        for origem in (OrigemDoLancamento.resultado, OrigemDoLancamento.merito_do_resultado)
        for lancamento in _lancamentos(sessao, cenario["guerreiro"], origem)
        if lancamento.referencia_id == resultado.id
    ]
    assert len(lancamentos) == 2
    for lancamento in lancamentos:
        assert lancamento.momento_do_fato == fato
        assert lancamento.registrado_em > fato

    corpo = cliente.get(
        _rota(cenario["guerreiro"]), headers=cenario["cabecalhos"](cenario["admin"])
    ).json()
    item = next(i for i in corpo["itens"] if i["origem"] == "merito_do_resultado")
    assert datetime.fromisoformat(item["momento_do_fato"]) == fato
    assert datetime.fromisoformat(item["registrado_em"]) > fato


def test_origem_sem_data_propria_repete_o_registro(sessao, cenario):
    (troca,) = _lancamentos(sessao, cenario["guerreiro"], OrigemDoLancamento.troca)
    # Em produção as duas vêm do mesmo `now()` da transação; a suíte troca o
    # `now()` por `clock_timestamp()` (conftest), daí a folga de microssegundos.
    assert abs(troca.registrado_em - troca.momento_do_fato) < timedelta(seconds=1)


def test_presenca_e_ocorrencia_levam_a_data_do_fato_delas(sessao, cenario):
    presenca = registrar_presenca(
        sessao,
        operador=cenario["mestre"],
        aula=cenario["aula"],
        guerreiro=cenario["guerreiro"],
        modo=ModoDeComprovacao.confirmacao.value,
        confirmador=cenario["mestre"],
        momento_do_fato=cenario["aula"].inicio_em,
    )
    sessao.commit()

    (da_presenca,) = [
        lancamento
        for lancamento in _lancamentos(sessao, cenario["guerreiro"], OrigemDoLancamento.presenca)
        if lancamento.referencia_id == presenca.id
    ]
    assert da_presenca.momento_do_fato == presenca.momento_do_fato
    (da_conduta,) = _lancamentos(
        sessao, cenario["guerreiro"], OrigemDoLancamento.ocorrencia_de_conduta
    )
    assert da_conduta.momento_do_fato == MOMENTO_DO_FATO


def test_lancamento_tardio_entra_na_posicao_do_fato(cliente, sessao, cenario):
    # Presença de 21/11 lançada antes; Resultado de 14/11 lançado depois.
    creditar_ponto_extra(
        sessao,
        guerreiro_id=cenario["guerreiro"].id,
        valor=5,
        origem=OrigemDoLancamento.presenca,
        referencia_id=None,
        momento_do_fato=datetime(2026, 11, 21, 15, 0, tzinfo=UTC),
    )
    sessao.commit()
    creditar_ponto_regular(
        sessao,
        guerreiro_id=cenario["guerreiro"].id,
        trilha_id=cenario["trilha"].id,
        valor=10,
        origem=OrigemDoLancamento.resultado,
        referencia_id=None,
        detalhe="Criar um desenho utilizando Leds",
        momento_do_fato=datetime(2026, 11, 14, 20, 0, tzinfo=UTC),
    )
    sessao.commit()

    itens = cliente.get(
        _rota(cenario["guerreiro"]), headers=cenario["cabecalhos"](cenario["admin"])
    ).json()["itens"]
    datas = [datetime.fromisoformat(item["momento_do_fato"]) for item in itens]
    assert datas == sorted(datas, reverse=True)
    posicao = {item["detalhe"]: indice for indice, item in enumerate(itens)}
    tardio = posicao["Criar um desenho utilizando Leds"]
    assert datas[tardio] == datetime(2026, 11, 14, 20, 0, tzinfo=UTC)
    assert datas[tardio - 1] == datetime(2026, 11, 21, 15, 0, tzinfo=UTC)


def test_fato_anterior_a_implantacao_nao_passa_da_linha_de_saldo_anterior(
    cliente, conexao, sessao, cenario
):
    conexao.execute(
        text(
            "INSERT INTO lancamento_de_pontuacao "
            "(id, guerreiro_id, conta, origem, valor, valor_no_acumulado, "
            "momento_do_fato, registrado_em) "
            "VALUES (gen_random_uuid(), :g, 'extra', 'saldo_anterior', 0, 0, "
            "'2026-07-01T00:00:00Z', '2026-07-01T00:00:00Z')"
        ),
        {"g": str(cenario["guerreiro"].id)},
    )
    creditar_ponto_regular(
        sessao,
        guerreiro_id=cenario["guerreiro"].id,
        trilha_id=cenario["trilha"].id,
        valor=5,
        origem=OrigemDoLancamento.resultado,
        referencia_id=None,
        momento_do_fato=datetime(2026, 6, 1, 10, 0, tzinfo=UTC),
    )
    sessao.commit()

    cabecalhos = cenario["cabecalhos"](cenario["admin"])
    itens = cliente.get(_rota(cenario["guerreiro"]), headers=cabecalhos).json()["itens"]
    assert itens[-1]["origem"] == "saldo_anterior"
    assert itens[-2]["origem"] == "resultado"

    # Página a página, a mesma ordem, sem repetir nem pular.
    paginado, cursor = [], None
    while True:
        params = {"tamanho": 2} | ({"cursor": cursor} if cursor else {})
        pagina = cliente.get(_rota(cenario["guerreiro"]), params=params, headers=cabecalhos)
        assert pagina.status_code == 200
        paginado += [item["id"] for item in pagina.json()["itens"]]
        cursor = pagina.json()["proximo_cursor"]
        if cursor is None:
            break
    assert paginado == [item["id"] for item in itens]


def test_cursor_antigo_e_recusado(cliente, cenario):
    from nucleo.paginacao import codificar_cursor

    antigo = codificar_cursor(
        {"registrado_em": "2026-11-10T13:00:00+00:00", "id": str(cenario["guerreiro"].id)}
    )
    resposta = cliente.get(
        _rota(cenario["guerreiro"]),
        params={"cursor": antigo},
        headers=cenario["cabecalhos"](cenario["admin"]),
    )
    assert resposta.status_code == 422
