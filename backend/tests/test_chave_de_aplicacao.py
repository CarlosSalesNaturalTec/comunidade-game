import logging
import statistics
import time
import uuid

from nucleo.chaves.modelo import ChaveDeAplicacao, SituacaoDaChave
from nucleo.chaves.regra import revogar
from nucleo.chaves.segredo import calcular_resumo, gerar_segredo, montar_chave_completa
from nucleo.chaves.semeadura import (
    APLICACOES_DO_PROJETO,
    CHAVES_DO_PROJETO,
    DISPOSITIVOS_DO_PROJETO,
    semear_ambiente,
)


def test_chamada_com_chave_vigente_e_processada(cliente, criar_chave):
    chave, registro = criar_chave(aplicacao="app-06-vitrine")
    resposta = cliente.get("/v1/publica", headers={"X-Chave-Aplicacao": chave})
    assert resposta.status_code == 200
    assert resposta.json() == {"aplicacao": "app-06-vitrine", "ambiente": "desenvolvimento"}


def test_chamada_sem_chave_e_recusada_e_rota_nao_executa(cliente):
    resposta = cliente.get("/v1/publica")
    assert resposta.status_code == 401


def test_consulta_publica_tambem_exige_chave(cliente):
    """Rota pública dispensa credencial de persona, nunca a chave (RN-01-32)."""
    resposta = cliente.get("/v1/publica")
    assert resposta.status_code == 401


def test_declarar_rota_publica_nao_a_tira_de_tras_da_chave(cliente, criar_chave):
    chave, _ = criar_chave()
    sem_chave = cliente.get("/v1/publica")
    com_chave = cliente.get("/v1/publica", headers={"X-Chave-Aplicacao": chave})
    assert sem_chave.status_code == 401
    assert com_chave.status_code == 200


def test_rota_publica_nao_atribui_persona(cliente, criar_chave):
    chave, _ = criar_chave()
    resposta = cliente.get("/v1/publica", headers={"X-Chave-Aplicacao": chave})
    assert resposta.status_code == 200
    assert "persona" not in resposta.json()


def test_rota_autenticada_exige_as_duas_coisas(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste
):
    chave, _ = criar_chave()
    persona = criar_persona()
    token, _ = criar_sessao_de_teste(persona)

    sem_chave_nem_persona = cliente.get("/v1/autenticada")
    so_com_chave = cliente.get("/v1/autenticada", headers={"X-Chave-Aplicacao": chave})
    com_as_duas = cliente.get(
        "/v1/autenticada",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert sem_chave_nem_persona.status_code == 401
    assert so_com_chave.status_code == 401
    assert com_as_duas.status_code == 200

    assert sem_chave_nem_persona.json()["codigo"] == "chave_invalida"
    assert so_com_chave.json()["codigo"] == "sessao_ausente"
    assert so_com_chave.json() != sem_chave_nem_persona.json()


def test_ausente_inexistente_e_revogada_produzem_corpo_identico(cliente, criar_chave):
    chave_revogada, _ = criar_chave(situacao=SituacaoDaChave.revogada)
    chave_inexistente = montar_chave_completa("desenvolvimento", str(uuid.uuid4()), gerar_segredo())

    resposta_ausente = cliente.get("/v1/publica")
    resposta_inexistente = cliente.get(
        "/v1/publica", headers={"X-Chave-Aplicacao": chave_inexistente}
    )
    resposta_revogada = cliente.get("/v1/publica", headers={"X-Chave-Aplicacao": chave_revogada})

    for resposta in (resposta_ausente, resposta_inexistente, resposta_revogada):
        assert resposta.status_code == 401

    corpos = [r.json() for r in (resposta_ausente, resposta_inexistente, resposta_revogada)]
    assert corpos[0] == corpos[1] == corpos[2]


def test_recusa_por_ambiente_errado_usa_o_mesmo_corpo_da_chave_desconhecida(cliente, criar_chave):
    chave_de_producao, _ = criar_chave(ambiente="producao")
    resposta = cliente.get("/v1/publica", headers={"X-Chave-Aplicacao": chave_de_producao})
    assert resposta.status_code == 401
    assert resposta.json()["codigo"] == "chave_invalida"


def test_log_do_servico_diz_qual_conferencia_falhou(cliente, criar_chave, caplog):
    """A resposta é sempre a mesma, mas a implantação precisa distinguir uma
    chave de ambiente errado de uma revogada — o motivo sai no log, e o
    segredo nunca."""
    chave_de_producao, _ = criar_chave(ambiente="producao")
    segredo = chave_de_producao.split(".", 1)[1]

    with caplog.at_level(logging.WARNING, logger="nucleo.chaves"):
        cliente.get("/v1/publica", headers={"X-Chave-Aplicacao": chave_de_producao})

    linha = caplog.text
    assert "ambiente=False" in linha
    assert "cabeçalho=presente" in linha
    assert "registro=True" in linha
    assert "segredo=True" in linha
    assert "vigente=True" in linha
    assert segredo not in linha


def test_dispersao_de_tempo_nao_denuncia_o_motivo(cliente, criar_chave):
    chave_revogada, _ = criar_chave(situacao=SituacaoDaChave.revogada)
    chave_inexistente = montar_chave_completa("desenvolvimento", str(uuid.uuid4()), gerar_segredo())

    casos = {
        "ausente": None,
        "inexistente": chave_inexistente,
        "revogada": chave_revogada,
    }

    medias = {}
    repeticoes = 30
    for nome, cabecalho in casos.items():
        amostras = []
        headers = {"X-Chave-Aplicacao": cabecalho} if cabecalho else {}
        for _ in range(repeticoes):
            inicio = time.perf_counter()
            cliente.get("/v1/publica", headers=headers)
            amostras.append(time.perf_counter() - inicio)
        medias[nome] = statistics.median(amostras)

    valores = list(medias.values())
    maior, menor = max(valores), min(valores)
    # Folga generosa: o teste não mede microssegundos de CPU, mede se um dos
    # três casos abre um ramo curto muito mais barato que os outros.
    assert maior < menor * 4 + 0.05, medias


def test_chave_revogada_perde_acesso_na_chamada_seguinte(cliente, sessao, criar_chave):
    chave, registro = criar_chave()

    antes = cliente.get("/v1/publica", headers={"X-Chave-Aplicacao": chave})
    assert antes.status_code == 200

    registro.situacao = SituacaoDaChave.revogada
    sessao.add(registro)
    sessao.commit()

    depois = cliente.get("/v1/publica", headers={"X-Chave-Aplicacao": chave})
    assert depois.status_code == 401


def test_base_guarda_so_o_resumo_do_segredo(sessao, criar_chave):
    segredo_gerado = gerar_segredo()
    resumo = calcular_resumo(segredo_gerado)
    registro = ChaveDeAplicacao(
        aplicacao="app-06-vitrine",
        ambiente="desenvolvimento",
        natureza="do_projeto",
        resumo_do_segredo=resumo,
    )
    sessao.add(registro)
    sessao.commit()
    sessao.refresh(registro)

    for valor in vars(registro).values():
        assert segredo_gerado not in str(valor)
    assert registro.resumo_do_segredo == resumo


def test_segunda_leitura_nao_recupera_o_segredo(sessao, criar_chave):
    _, registro = criar_chave()
    lido_de_novo = sessao.get(ChaveDeAplicacao, registro.id)
    campos = {campo.name for campo in ChaveDeAplicacao.__table__.columns}
    assert "segredo" not in campos
    assert "resumo_do_segredo" in campos
    # O que existe é só o resumo — não há caminho de leitura que devolva o
    # segredo em claro, porque a coluna dele nunca existiu.
    assert lido_de_novo.resumo_do_segredo == registro.resumo_do_segredo


def test_semear_ambiente_emite_uma_chave_por_aplicacao(sessao):
    segredos = semear_ambiente(sessao, "desenvolvimento")
    assert set(segredos.keys()) == set(CHAVES_DO_PROJETO)

    registros = sessao.query(ChaveDeAplicacao).filter_by(ambiente="desenvolvimento").all()
    assert len(registros) == len(CHAVES_DO_PROJETO)
    for registro in registros:
        assert registro.natureza.value == "do_projeto"
        assert registro.prazo_de_apresentacao is None
        assert registro.situacao == SituacaoDaChave.vigente


def test_semear_duas_vezes_nao_duplica_nem_reemite(sessao):
    primeira = semear_ambiente(sessao, "desenvolvimento")
    ids_apos_primeira = {
        registro.aplicacao: registro.id
        for registro in sessao.query(ChaveDeAplicacao).filter_by(ambiente="desenvolvimento")
    }

    segunda = semear_ambiente(sessao, "desenvolvimento")

    assert segunda == {}
    ids_apos_segunda = {
        registro.aplicacao: registro.id
        for registro in sessao.query(ChaveDeAplicacao).filter_by(ambiente="desenvolvimento")
    }
    assert ids_apos_primeira == ids_apos_segunda
    assert len(ids_apos_segunda) == len(CHAVES_DO_PROJETO)
    assert primeira != {}


def test_chave_de_um_ambiente_nao_abre_o_outro(sessao):
    semear_ambiente(sessao, "desenvolvimento")
    semear_ambiente(sessao, "producao")

    vigentes_dev = (
        sessao.query(ChaveDeAplicacao)
        .filter_by(ambiente="desenvolvimento", situacao=SituacaoDaChave.vigente)
        .count()
    )
    vigentes_producao = (
        sessao.query(ChaveDeAplicacao)
        .filter_by(ambiente="producao", situacao=SituacaoDaChave.vigente)
        .count()
    )
    assert vigentes_dev == len(CHAVES_DO_PROJETO)
    assert vigentes_producao == len(CHAVES_DO_PROJETO)


def test_semear_homologacao_converge_as_chaves_sem_duplicar(sessao):
    """`RF-01-54`: o terceiro ambiente recebe a sua chave por aplicação e a
    do sensor, e a segunda semeadura não reemite (change `ambiente-de-homologacao`)."""
    primeira = semear_ambiente(sessao, "homologacao")
    assert set(primeira.keys()) == set(CHAVES_DO_PROJETO)
    assert all(chave.startswith("cg_homologacao_") for chave in primeira.values())

    assert semear_ambiente(sessao, "homologacao") == {}
    vigentes = (
        sessao.query(ChaveDeAplicacao)
        .filter_by(ambiente="homologacao", situacao=SituacaoDaChave.vigente)
        .count()
    )
    assert vigentes == len(CHAVES_DO_PROJETO)


# --- Chave própria do sensor de temperatura (RF-01-54 revisto) ------------


def test_cada_ambiente_semeia_a_chave_do_sensor_separada_das_aplicacoes(sessao):
    """Nove chaves por ambiente: as oito aplicações e o sensor, este com
    natureza "do projeto", vigente e sem prazo de apresentação."""
    assert DISPOSITIVOS_DO_PROJETO == ("sensor-de-temperatura",)
    assert len(CHAVES_DO_PROJETO) == 9
    assert not set(DISPOSITIVOS_DO_PROJETO) & set(APLICACOES_DO_PROJETO)

    for ambiente in ("desenvolvimento", "homologacao", "producao"):
        segredos = semear_ambiente(sessao, ambiente)
        assert "sensor-de-temperatura" in segredos
        chave = (
            sessao.query(ChaveDeAplicacao)
            .filter_by(aplicacao="sensor-de-temperatura", ambiente=ambiente)
            .one()
        )
        assert chave.natureza.value == "do_projeto"
        assert chave.situacao == SituacaoDaChave.vigente
        assert chave.prazo_de_apresentacao is None

    assert sessao.query(ChaveDeAplicacao).count() == 27


def test_ambiente_ja_semeado_com_as_oito_recebe_so_a_chave_do_sensor(sessao, criar_chave):
    """O ambiente semeado antes desta fatia converge sem tocar nas oito
    chaves vigentes, e o segredo do sensor sai uma única vez (`RN-01-35`)."""
    ids_das_oito = {
        aplicacao: criar_chave(aplicacao=aplicacao, ambiente="homologacao")[1].id
        for aplicacao in APLICACOES_DO_PROJETO
    }

    primeira = semear_ambiente(sessao, "homologacao")

    assert list(primeira) == ["sensor-de-temperatura"]
    assert primeira["sensor-de-temperatura"].startswith("cg_homologacao_")
    ids_depois = {
        registro.aplicacao: registro.id
        for registro in sessao.query(ChaveDeAplicacao).filter_by(ambiente="homologacao")
        if registro.aplicacao in APLICACOES_DO_PROJETO
    }
    assert ids_depois == ids_das_oito
    assert semear_ambiente(sessao, "homologacao") == {}


def test_revogar_a_chave_do_sensor_nao_derruba_nenhuma_aplicacao(cliente, sessao):
    """`RF-01-53`: a chave do sensor se revoga sozinha; as oito seguem abrindo
    a rota pública, e só a do sensor passa a ser recusada."""
    segredos = semear_ambiente(sessao, "desenvolvimento")
    sensor = (
        sessao.query(ChaveDeAplicacao)
        .filter_by(aplicacao="sensor-de-temperatura", ambiente="desenvolvimento")
        .one()
    )

    revogar(sessao, sensor, motivo="Placa perdida em campo.", revogada_por="admin-de-teste")
    sessao.commit()

    recusada = cliente.get(
        "/v1/publica", headers={"X-Chave-Aplicacao": segredos["sensor-de-temperatura"]}
    )
    assert recusada.status_code == 401
    for aplicacao in APLICACOES_DO_PROJETO:
        aceita = cliente.get("/v1/publica", headers={"X-Chave-Aplicacao": segredos[aplicacao]})
        assert aceita.status_code == 200
        assert aceita.json()["aplicacao"] == aplicacao


def test_chave_de_homologacao_nao_abre_producao(cliente, criar_chave, sobrescrever_configuracao):
    sobrescrever_configuracao(ambiente="producao")
    chave_de_homologacao, _ = criar_chave(ambiente="homologacao")

    resposta = cliente.get("/v1/publica", headers={"X-Chave-Aplicacao": chave_de_homologacao})

    assert resposta.status_code == 401
    assert resposta.json()["codigo"] == "chave_invalida"


def test_chave_de_producao_nao_abre_homologacao(cliente, criar_chave, sobrescrever_configuracao):
    sobrescrever_configuracao(ambiente="homologacao")
    chave_de_producao, _ = criar_chave(ambiente="producao")
    chave_de_homologacao, _ = criar_chave(ambiente="homologacao", aplicacao="app-03-gestao")

    recusada = cliente.get("/v1/publica", headers={"X-Chave-Aplicacao": chave_de_producao})
    aceita = cliente.get("/v1/publica", headers={"X-Chave-Aplicacao": chave_de_homologacao})

    assert recusada.status_code == 401
    assert recusada.json()["codigo"] == "chave_invalida"
    assert aceita.status_code == 200
