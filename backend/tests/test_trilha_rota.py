from nucleo.conteudos.modelo import AutoriaDoConteudo, TipoDeConteudo
from nucleo.personas.modelo import Papel
from nucleo.poderes.modelo import NaturezaDoPoder
from nucleo.trilhas.modelo import EtapaDoCiclo, SituacaoDaTrilha


def _criar_trilha_completa_pela_rota(cliente, cabecalhos, poder, criar_tipo_de_coleta, mestre):
    """Trilha em rascunho que atende às três travas de publicação, montada
    só por HTTP: sondagem, desafio de coleta e culminância."""
    resposta_trilha = cliente.post(
        "/v1/trilhas",
        json={
            "nome": "Robô Educa",
            "objetivo": "Construir o próprio robô.",
            "area_do_conhecimento": "Programação e Robótica",
            "poder_id": str(poder.id),
        },
        headers=cabecalhos,
    )
    assert resposta_trilha.status_code == 201
    trilha_id = resposta_trilha.json()["id"]

    resposta_missao = cliente.post(
        f"/v1/trilhas/{trilha_id}/missoes",
        json={
            "titulo": "Sondagem",
            "posicao": 1,
            "nivel_de_dificuldade": 1,
            "obrigatoria": True,
            "etapa_do_ciclo": EtapaDoCiclo.abertura.value,
            "e_sondagem": True,
        },
        headers=cabecalhos,
    )
    assert resposta_missao.status_code == 201
    missao_id = resposta_missao.json()["id"]

    tipo_de_coleta = criar_tipo_de_coleta(mestre)
    resposta_desafio = cliente.post(
        "/v1/desafios-de-coleta",
        json={
            "missao_id": missao_id,
            "tipo_de_coleta_id": str(tipo_de_coleta.id),
            "cadencia": "semanal",
            "vigencia_inicio": "2026-01-01T00:00:00-03:00",
            "vigencia_fim": "2026-12-31T00:00:00-03:00",
            "granularidade_exigida": "rua",
            "registros_que_pontuam_por_periodo": 1,
        },
        headers=cabecalhos,
    )
    assert resposta_desafio.status_code == 201

    resposta_culminancia = cliente.post(
        f"/v1/trilhas/{trilha_id}/culminancia",
        json={
            "descricao": "Um robô que resolve um problema da comunidade.",
            "modalidade": "individual",
            "criterio_de_validacao": "O robô precisa funcionar.",
        },
        headers=cabecalhos,
    )
    assert resposta_culminancia.status_code == 200

    return trilha_id


def test_mestre_cria_trilha_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_poder
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    poder = criar_poder(mestre, natureza=NaturezaDoPoder.de_guerreiro)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.post(
        "/v1/trilhas",
        json={
            "nome": "Robô Educa",
            "objetivo": "Construir o próprio robô.",
            "area_do_conhecimento": "Programação e Robótica",
            "poder_id": str(poder.id),
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 201
    corpo = resposta.json()
    assert corpo["nome"] == "Robô Educa"
    assert corpo["situacao"] == "rascunho"


def test_trilha_com_poder_fora_da_natureza_e_recusada_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_poder
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    poder_sustentador = criar_poder(mestre, natureza=NaturezaDoPoder.derivado_do_aporte)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.post(
        "/v1/trilhas",
        json={
            "nome": "Trilha inválida",
            "objetivo": "Objetivo.",
            "area_do_conhecimento": "Tecnologia",
            "poder_id": str(poder_sustentador.id),
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 422


def test_criar_trilha_sem_persona_em_sessao_e_recusada(cliente, criar_chave):
    chave, _ = criar_chave()

    resposta = cliente.post(
        "/v1/trilhas",
        json={
            "nome": "Trilha",
            "objetivo": "Objetivo.",
            "area_do_conhecimento": "Tecnologia",
            "poder_id": None,
        },
        headers={"X-Chave-Aplicacao": chave},
    )

    assert resposta.status_code == 401


def test_mestre_le_o_proprio_rascunho_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.get(
        "/v1/trilhas/minhas",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 200
    ids = [item["id"] for item in resposta.json()]
    assert str(trilha.id) in ids


def test_rascunho_alheio_nao_aparece_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre_autor = criar_persona(Papel.mestre)
    outro_mestre = criar_persona(Papel.mestre)
    criar_trilha(mestre_autor)
    token, _ = criar_sessao_de_teste(outro_mestre)

    resposta = cliente.get(
        "/v1/trilhas/minhas",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 200
    assert resposta.json() == []


def test_consulta_de_minhas_trilhas_nao_exige_comunidade(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    criar_trilha(mestre)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.get(
        "/v1/trilhas/minhas",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 200
    assert len(resposta.json()) == 1


def test_mestre_autor_acrescenta_missao_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.post(
        f"/v1/trilhas/{trilha.id}/missoes",
        json={
            "titulo": "Primeira missão",
            "posicao": 1,
            "nivel_de_dificuldade": 1,
            "obrigatoria": True,
            "etapa_do_ciclo": EtapaDoCiclo.abertura.value,
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 201
    corpo = resposta.json()
    assert corpo["titulo"] == "Primeira missão"
    assert corpo["trilha_id"] == str(trilha.id)


def test_missao_sem_obrigatoriedade_e_recusada_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.post(
        f"/v1/trilhas/{trilha.id}/missoes",
        json={
            "titulo": "Missão",
            "posicao": 1,
            "nivel_de_dificuldade": 1,
            "etapa_do_ciclo": EtapaDoCiclo.abertura.value,
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 422
    assert resposta.json()["campo"] == "obrigatoria"


def test_sondagem_fora_da_primeira_posicao_e_recusada_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.post(
        f"/v1/trilhas/{trilha.id}/missoes",
        json={
            "titulo": "Sondagem",
            "posicao": 2,
            "nivel_de_dificuldade": 1,
            "obrigatoria": True,
            "etapa_do_ciclo": EtapaDoCiclo.abertura.value,
            "e_sondagem": True,
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 422
    assert resposta.json()["campo"] == "e_sondagem"


def test_segunda_sondagem_e_recusada_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    criar_missao(trilha, mestre, posicao=1, e_sondagem=True)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.post(
        f"/v1/trilhas/{trilha.id}/missoes",
        json={
            "titulo": "Segunda sondagem",
            "posicao": 1,
            "nivel_de_dificuldade": 1,
            "obrigatoria": True,
            "etapa_do_ciclo": EtapaDoCiclo.abertura.value,
            "e_sondagem": True,
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 422
    assert resposta.json()["campo"] == "e_sondagem"


def test_mestre_nao_autor_e_recusado_ao_criar_missao_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre_autor = criar_persona(Papel.mestre)
    outro_mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre_autor)
    token, _ = criar_sessao_de_teste(outro_mestre)

    resposta = cliente.post(
        f"/v1/trilhas/{trilha.id}/missoes",
        json={
            "titulo": "Missão",
            "posicao": 1,
            "nivel_de_dificuldade": 1,
            "obrigatoria": True,
            "etapa_do_ciclo": EtapaDoCiclo.abertura.value,
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 403


def test_mestre_autor_cria_atividade_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.post(
        f"/v1/missoes/{missao.id}/atividades",
        json={
            "titulo": "Montagem do robô",
            "descricao": "Montar o chassi.",
            "modalidade": "individual",
            "formato": "presencial",
            "natureza": "construcao",
            "producao_esperada": "Construir o próprio robô.",
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 201
    corpo = resposta.json()
    assert corpo["titulo"] == "Montagem do robô"
    assert corpo["missao_id"] == str(missao.id)


def test_atividade_sem_formato_e_recusada_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.post(
        f"/v1/missoes/{missao.id}/atividades",
        json={
            "titulo": "Atividade",
            "modalidade": "individual",
            "natureza": "construcao",
            "producao_esperada": "Construir algo.",
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 422
    assert resposta.json()["campo"] == "formato"


def test_natureza_nova_e_aceita_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.post(
        f"/v1/missoes/{missao.id}/atividades",
        json={
            "titulo": "Roda de capoeira",
            "modalidade": "em_equipe",
            "formato": "presencial",
            "natureza": "expressao_artistica",
            "producao_esperada": "Executar a sequência.",
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 201
    assert resposta.json()["natureza"] == "expressao_artistica"


def test_mestre_nao_autor_e_recusado_ao_criar_atividade_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre_autor = criar_persona(Papel.mestre)
    outro_mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre_autor)
    missao = criar_missao(trilha, mestre_autor)
    token, _ = criar_sessao_de_teste(outro_mestre)

    resposta = cliente.post(
        f"/v1/missoes/{missao.id}/atividades",
        json={
            "titulo": "Atividade",
            "modalidade": "individual",
            "formato": "presencial",
            "natureza": "construcao",
            "producao_esperada": "Construir algo.",
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 403


def test_mestre_autor_declara_cadencia_de_retomada_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.post(
        f"/v1/missoes/{missao.id}/retomada",
        json={"cadencia_de_retomada": [2, 7, 21]},
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 200
    assert resposta.json()["cadencia_de_retomada"] == [2, 7, 21]

    resposta_substituta = cliente.post(
        f"/v1/missoes/{missao.id}/retomada",
        json={"cadencia_de_retomada": [3]},
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta_substituta.status_code == 200
    assert resposta_substituta.json()["cadencia_de_retomada"] == [3]


def test_mestre_nao_autor_e_recusado_ao_declarar_cadencia_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre_autor = criar_persona(Papel.mestre)
    outro_mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre_autor)
    missao = criar_missao(trilha, mestre_autor)
    token, _ = criar_sessao_de_teste(outro_mestre)

    resposta = cliente.post(
        f"/v1/missoes/{missao.id}/retomada",
        json={"cadencia_de_retomada": [2, 7, 21]},
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 403


def test_fluxo_completo_de_autoria_destrava_rotas_orfas(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_poder,
    criar_tipo_de_coleta,
    criar_tipo_de_recurso,
):
    """Cria trilha → missão → atividade só por HTTP e usa os identificadores
    devolvidos para destravar as três rotas órfãs da proposal (`POST
    /desafios-de-coleta` e `POST /trilhas/{id}/recompensas-de-marco`)."""
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    poder = criar_poder(mestre, natureza=NaturezaDoPoder.de_guerreiro)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}

    resposta_trilha = cliente.post(
        "/v1/trilhas",
        json={
            "nome": "Robô Educa",
            "objetivo": "Construir o próprio robô.",
            "area_do_conhecimento": "Programação e Robótica",
            "poder_id": str(poder.id),
        },
        headers=cabecalhos,
    )
    assert resposta_trilha.status_code == 201
    trilha_id = resposta_trilha.json()["id"]

    resposta_missao = cliente.post(
        f"/v1/trilhas/{trilha_id}/missoes",
        json={
            "titulo": "Primeira missão",
            "posicao": 1,
            "nivel_de_dificuldade": 1,
            "obrigatoria": True,
            "etapa_do_ciclo": EtapaDoCiclo.abertura.value,
        },
        headers=cabecalhos,
    )
    assert resposta_missao.status_code == 201
    missao_id = resposta_missao.json()["id"]

    resposta_atividade = cliente.post(
        f"/v1/missoes/{missao_id}/atividades",
        json={
            "titulo": "Montagem do robô",
            "modalidade": "individual",
            "formato": "presencial",
            "natureza": "construcao",
            "producao_esperada": "Construir o próprio robô.",
        },
        headers=cabecalhos,
    )
    assert resposta_atividade.status_code == 201

    tipo_de_coleta = criar_tipo_de_coleta(mestre)
    resposta_desafio_de_coleta = cliente.post(
        "/v1/desafios-de-coleta",
        json={
            "missao_id": missao_id,
            "tipo_de_coleta_id": str(tipo_de_coleta.id),
            "cadencia": "semanal",
            "vigencia_inicio": "2026-01-01T00:00:00-03:00",
            "vigencia_fim": "2026-12-31T00:00:00-03:00",
            "granularidade_exigida": "rua",
            "registros_que_pontuam_por_periodo": 1,
        },
        headers=cabecalhos,
    )
    assert resposta_desafio_de_coleta.status_code == 201

    tipo_de_recurso = criar_tipo_de_recurso(mestre, finalidade="recompensa")
    resposta_recompensa = cliente.post(
        f"/v1/trilhas/{trilha_id}/recompensas-de-marco",
        json={
            "missao_id": missao_id,
            "tipo_de_recurso_id": str(tipo_de_recurso.id),
            "quantidade": "30",
        },
        headers=cabecalhos,
    )
    assert resposta_recompensa.status_code == 201


def test_mestre_autor_publica_a_propria_trilha_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_poder, criar_tipo_de_coleta
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    poder = criar_poder(mestre, natureza=NaturezaDoPoder.de_guerreiro)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}
    trilha_id = _criar_trilha_completa_pela_rota(
        cliente, cabecalhos, poder, criar_tipo_de_coleta, mestre
    )

    resposta = cliente.post(f"/v1/trilhas/{trilha_id}/publicacao", headers=cabecalhos)

    assert resposta.status_code == 200
    assert resposta.json()["situacao"] == "publicada"


def test_trilha_sem_etiqueta_ods_publica_no_ciclo_01(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_poder, criar_tipo_de_coleta
):
    """`RF-09-93`: a falta de etiqueta ODS não é trava de publicação no
    Ciclo 01 — a trava do `RF-09-96` é do Ciclo 02."""
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    poder = criar_poder(mestre, natureza=NaturezaDoPoder.de_guerreiro)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}
    trilha_id = _criar_trilha_completa_pela_rota(
        cliente, cabecalhos, poder, criar_tipo_de_coleta, mestre
    )

    resposta = cliente.post(f"/v1/trilhas/{trilha_id}/publicacao", headers=cabecalhos)

    assert resposta.status_code == 200
    corpo = resposta.json()
    assert corpo["situacao"] == "publicada"
    assert corpo["etiquetas_ods"] == []
    assert corpo["cobertura_ods"]["objetivos"] == []


def test_publicacao_por_outro_mestre_e_recusada_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre_autor = criar_persona(Papel.mestre)
    outro_mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre_autor)
    token, _ = criar_sessao_de_teste(outro_mestre)

    resposta = cliente.post(
        f"/v1/trilhas/{trilha.id}/publicacao",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 403


def test_admin_despublica_trilha_publicada_com_motivo_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    admin = criar_persona(Papel.admin)
    trilha = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    token, _ = criar_sessao_de_teste(admin)

    resposta = cliente.post(
        f"/v1/trilhas/{trilha.id}/despublicacao",
        json={"motivo": "Conteúdo desatualizado."},
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 200
    corpo = resposta.json()
    assert corpo["situacao"] == "despublicada"
    assert corpo["motivo_da_situacao"] == "Conteúdo desatualizado."


def test_despublicacao_sem_motivo_e_recusada_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    admin = criar_persona(Papel.admin)
    trilha = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    token, _ = criar_sessao_de_teste(admin)

    resposta = cliente.post(
        f"/v1/trilhas/{trilha.id}/despublicacao",
        json={"motivo": ""},
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 422


def test_mestre_nao_despublica_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.post(
        f"/v1/trilhas/{trilha.id}/despublicacao",
        json={"motivo": "Motivo qualquer."},
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 403


def test_despublicacao_de_rascunho_e_recusada_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    admin = criar_persona(Papel.admin)
    trilha = criar_trilha(mestre)
    token, _ = criar_sessao_de_teste(admin)

    resposta = cliente.post(
        f"/v1/trilhas/{trilha.id}/despublicacao",
        json={"motivo": "Motivo qualquer."},
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 422


def test_mestre_autor_republica_trilha_corrigida_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_poder, criar_tipo_de_coleta
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    admin = criar_persona(Papel.admin)
    poder = criar_poder(mestre, natureza=NaturezaDoPoder.de_guerreiro)
    token_mestre, _ = criar_sessao_de_teste(mestre)
    token_admin, _ = criar_sessao_de_teste(admin)
    cabecalhos_mestre = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token_mestre}"}
    cabecalhos_admin = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token_admin}"}

    trilha_id = _criar_trilha_completa_pela_rota(
        cliente, cabecalhos_mestre, poder, criar_tipo_de_coleta, mestre
    )
    cliente.post(f"/v1/trilhas/{trilha_id}/publicacao", headers=cabecalhos_mestre)
    resposta_despublicacao = cliente.post(
        f"/v1/trilhas/{trilha_id}/despublicacao",
        json={"motivo": "Corrigir a descrição."},
        headers=cabecalhos_admin,
    )
    assert resposta_despublicacao.status_code == 200

    resposta_republicacao = cliente.post(
        f"/v1/trilhas/{trilha_id}/publicacao", headers=cabecalhos_mestre
    )

    assert resposta_republicacao.status_code == 200
    corpo = resposta_republicacao.json()
    assert corpo["situacao"] == "publicada"
    assert corpo["motivo_da_situacao"] is None


def test_republicacao_reconfere_as_travas_pela_rota(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    criar_desafio_de_coleta,
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre, situacao=SituacaoDaTrilha.despublicada)
    missao = criar_missao(trilha, mestre, posicao=1, e_sondagem=True)
    criar_desafio_de_coleta(missao, mestre)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.post(
        f"/v1/trilhas/{trilha.id}/publicacao",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 422
    assert "culminância" in resposta.json()["mensagem"]


def test_get_trilha_publica_serve_so_publicada(cliente, criar_chave, criar_persona, criar_trilha):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha_publicada = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    trilha_rascunho = criar_trilha(mestre, situacao=SituacaoDaTrilha.rascunho)
    trilha_despublicada = criar_trilha(mestre, situacao=SituacaoDaTrilha.despublicada)

    resposta_publicada = cliente.get(
        f"/v1/trilhas/{trilha_publicada.id}", headers={"X-Chave-Aplicacao": chave}
    )
    resposta_rascunho = cliente.get(
        f"/v1/trilhas/{trilha_rascunho.id}", headers={"X-Chave-Aplicacao": chave}
    )
    resposta_despublicada = cliente.get(
        f"/v1/trilhas/{trilha_despublicada.id}", headers={"X-Chave-Aplicacao": chave}
    )

    assert resposta_publicada.status_code == 200
    corpo = resposta_publicada.json()
    assert corpo["licenca"] == "CC BY-SA"
    assert corpo["situacao"] == "publicada"
    assert resposta_rascunho.status_code == 404
    assert resposta_despublicada.status_code == 404


def test_get_trilha_publica_traz_a_culminancia_declarada(
    cliente, criar_chave, criar_persona, criar_trilha, criar_culminancia
):
    """`RF-05-39`: a App 05 lê a culminância pela mesma leitura pública da
    trilha, sem rota própria de leitura."""
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha_com_culminancia = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    criar_culminancia(trilha_com_culminancia, mestre)
    trilha_sem_culminancia = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)

    resposta_com = cliente.get(
        f"/v1/trilhas/{trilha_com_culminancia.id}", headers={"X-Chave-Aplicacao": chave}
    )
    resposta_sem = cliente.get(
        f"/v1/trilhas/{trilha_sem_culminancia.id}", headers={"X-Chave-Aplicacao": chave}
    )

    assert resposta_com.status_code == 200
    assert resposta_com.json()["culminancia"]["modalidade"] == "em_equipe"
    assert resposta_sem.status_code == 200
    assert resposta_sem.json()["culminancia"] is None


def test_motivo_da_despublicacao_aparece_em_minhas_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    admin = criar_persona(Papel.admin)
    trilha = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    token_admin, _ = criar_sessao_de_teste(admin)
    token_mestre, _ = criar_sessao_de_teste(mestre)

    cliente.post(
        f"/v1/trilhas/{trilha.id}/despublicacao",
        json={"motivo": "Conteúdo desatualizado."},
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token_admin}"},
    )

    resposta = cliente.get(
        "/v1/trilhas/minhas",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token_mestre}"},
    )

    assert resposta.status_code == 200
    trilha_na_lista = next(item for item in resposta.json() if item["id"] == str(trilha.id))
    assert trilha_na_lista["situacao"] == "despublicada"
    assert trilha_na_lista["motivo_da_situacao"] == "Conteúdo desatualizado."


def test_desafio_de_coleta_declarado_aparece_na_missao_pela_rota(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    criar_desafio_de_coleta,
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    desafio = criar_desafio_de_coleta(missao, mestre)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.get(
        "/v1/trilhas/minhas",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 200
    trilha_na_lista = next(item for item in resposta.json() if item["id"] == str(trilha.id))
    missao_na_lista = next(
        item for item in trilha_na_lista["missoes"] if item["id"] == str(missao.id)
    )
    assert len(missao_na_lista["desafios_de_coleta"]) == 1
    assert missao_na_lista["desafios_de_coleta"][0]["id"] == str(desafio.id)
    assert missao_na_lista["desafios_de_coleta"][0]["cadencia"] == "semanal"


def test_missao_sem_desafio_de_coleta_vem_com_lista_vazia_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.get(
        "/v1/trilhas/minhas",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 200
    trilha_na_lista = next(item for item in resposta.json() if item["id"] == str(trilha.id))
    missao_na_lista = next(
        item for item in trilha_na_lista["missoes"] if item["id"] == str(missao.id)
    )
    assert missao_na_lista["desafios_de_coleta"] == []


def test_desafio_de_coleta_de_trilha_alheia_nao_aparece_pela_rota(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    criar_desafio_de_coleta,
):
    chave, _ = criar_chave()
    mestre_autor = criar_persona(Papel.mestre)
    outro_mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre_autor)
    missao = criar_missao(trilha, mestre_autor)
    criar_desafio_de_coleta(missao, mestre_autor)
    token, _ = criar_sessao_de_teste(outro_mestre)

    resposta = cliente.get(
        "/v1/trilhas/minhas",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 200
    assert resposta.json() == []


def test_trilha_sem_conteudo_algum_continua_publicando_por_tres_travas(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_poder, criar_tipo_de_coleta
):
    """`RN-09-01` a `RN-09-03`: `conteudo-e-bibliografia-da-missao` não toca
    `trilhas.regra` — as três travas de publicação continuam sendo as
    únicas, sem conteúdo nem bibliografia declarados."""
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    poder = criar_poder(mestre, natureza=NaturezaDoPoder.de_guerreiro)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}
    trilha_id = _criar_trilha_completa_pela_rota(
        cliente, cabecalhos, poder, criar_tipo_de_coleta, mestre
    )

    resposta = cliente.post(f"/v1/trilhas/{trilha_id}/publicacao", headers=cabecalhos)

    assert resposta.status_code == 200
    assert resposta.json()["situacao"] == "publicada"


def test_leitura_publica_traz_conteudo_fonte_e_bibliografia_so_quando_publicada(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_poder, criar_tipo_de_coleta
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    poder = criar_poder(mestre, natureza=NaturezaDoPoder.de_guerreiro)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}
    trilha_id = _criar_trilha_completa_pela_rota(
        cliente, cabecalhos, poder, criar_tipo_de_coleta, mestre
    )
    missao_id = cliente.get("/v1/trilhas/minhas", headers=cabecalhos).json()[0]["missoes"][0]["id"]

    resposta_conteudo = cliente.post(
        f"/v1/missoes/{missao_id}/conteudos",
        json={
            "tipo": "texto",
            "corpo": "Trecho citado de outro autor.",
            "autoria": "terceiro",
            "fonte": "Autor Exemplo, 2020.",
        },
        headers=cabecalhos,
    )
    assert resposta_conteudo.status_code == 201

    resposta_bibliografia = cliente.post(
        f"/v1/missoes/{missao_id}/bibliografia",
        json={"titulo": "Robótica Educativa", "capitulo": "Capítulo 3"},
        headers=cabecalhos,
    )
    assert resposta_bibliografia.status_code == 201

    resposta_leitura_em_rascunho = cliente.get(
        f"/v1/trilhas/{trilha_id}", headers={"X-Chave-Aplicacao": chave}
    )
    assert resposta_leitura_em_rascunho.status_code == 404

    cliente.post(f"/v1/trilhas/{trilha_id}/publicacao", headers=cabecalhos)

    resposta_leitura = cliente.get(f"/v1/trilhas/{trilha_id}", headers={"X-Chave-Aplicacao": chave})

    assert resposta_leitura.status_code == 200
    corpo = resposta_leitura.json()
    assert corpo["licenca"] == "CC BY-SA"
    missao = next(m for m in corpo["missoes"] if m["id"] == missao_id)
    assert len(missao["conteudos"]) == 1
    assert missao["conteudos"][0]["fonte"] == "Autor Exemplo, 2020."
    assert len(missao["bibliografia"]) == 1
    assert missao["bibliografia"][0]["titulo"] == "Robótica Educativa"


def test_leitura_publica_nunca_traz_a_alternativa_correta_do_desafio(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_poder, criar_tipo_de_coleta
):
    """A resposta certa do desafio de desbloqueio é só do Mestre autor — a
    leitura pública que a App 05 e a App 01 consultam nunca a expõe
    (design — decisão 4)."""
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    poder = criar_poder(mestre, natureza=NaturezaDoPoder.de_guerreiro)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}
    trilha_id = _criar_trilha_completa_pela_rota(
        cliente, cabecalhos, poder, criar_tipo_de_coleta, mestre
    )
    missao_id = cliente.get("/v1/trilhas/minhas", headers=cabecalhos).json()[0]["missoes"][0]["id"]

    resposta_declaracao = cliente.post(
        f"/v1/missoes/{missao_id}/desbloqueio",
        json={
            "tipo": "quiz",
            "perguntas": [
                {
                    "enunciado": "Quanto é 1 + 1?",
                    "alternativas": ["1", "2", "3", "4"],
                    "alternativa_correta": 2,
                },
                {
                    "enunciado": "Quanto é 2 + 2?",
                    "alternativas": ["2", "3", "4", "5"],
                    "alternativa_correta": 3,
                },
            ],
        },
        headers=cabecalhos,
    )
    assert resposta_declaracao.status_code == 200
    perguntas = resposta_declaracao.json()["perguntas_do_desbloqueio"]
    assert [pergunta["alternativa_correta"] for pergunta in perguntas] == [2, 3]

    cliente.post(f"/v1/trilhas/{trilha_id}/publicacao", headers=cabecalhos)
    resposta_leitura = cliente.get(f"/v1/trilhas/{trilha_id}", headers={"X-Chave-Aplicacao": chave})

    assert resposta_leitura.status_code == 200
    missao = next(m for m in resposta_leitura.json()["missoes"] if m["id"] == missao_id)
    assert "perguntas_do_desbloqueio" not in missao
    assert "tipo_do_desafio_de_desbloqueio" not in missao


def test_mestre_duplica_trilha_pela_rota(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_poder,
    criar_trilha,
    criar_missao,
):
    chave, _ = criar_chave()
    autor = criar_persona(Papel.mestre)
    poder = criar_poder(autor)
    trilha = criar_trilha(autor, poder=poder, situacao=SituacaoDaTrilha.publicada)
    criar_missao(trilha, autor)
    outro_mestre = criar_persona(Papel.mestre)
    token, _ = criar_sessao_de_teste(outro_mestre)
    headers = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}

    resposta = cliente.post(f"/v1/trilhas/{trilha.id}/duplicacao", headers=headers)

    assert resposta.status_code == 201
    corpo = resposta.json()
    assert corpo["id"] != str(trilha.id)
    assert corpo["situacao"] == SituacaoDaTrilha.rascunho.value


def test_admin_nao_duplica_trilha_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    chave, _ = criar_chave()
    autor = criar_persona(Papel.mestre)
    trilha = criar_trilha(autor, situacao=SituacaoDaTrilha.publicada)
    admin = criar_persona(Papel.admin)
    token, _ = criar_sessao_de_teste(admin)

    resposta = cliente.post(
        f"/v1/trilhas/{trilha.id}/duplicacao",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 403


# `RF-09-26`, `RF-09-118`, `RF-09-119`: a leitura das trilhas próprias é a
# única porta por onde o Mestre autor reabre o desafio que declarou. Sem ela
# o desafio só existia na resposta da própria declaração, e gravar de novo
# em sessão nova substituía o quiz inteiro.


def _declarar_quiz(cliente, cabecalhos, missao_id, perguntas):
    resposta = cliente.post(
        f"/v1/missoes/{missao_id}/desbloqueio",
        json={"tipo": "quiz", "perguntas": perguntas},
        headers=cabecalhos,
    )
    assert resposta.status_code == 200
    return resposta.json()


def _missao_das_minhas_trilhas(cliente, cabecalhos, trilha_id, missao_id):
    resposta = cliente.get("/v1/trilhas/minhas", headers=cabecalhos)
    assert resposta.status_code == 200
    trilha = next(item for item in resposta.json() if item["id"] == str(trilha_id))
    return next(missao for missao in trilha["missoes"] if missao["id"] == str(missao_id))


def test_minhas_trilhas_devolvem_o_quiz_com_a_alternativa_correta(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}
    _declarar_quiz(
        cliente,
        cabecalhos,
        missao.id,
        [
            {
                "enunciado": f"Pergunta {numero}?",
                "alternativas": ["a", "b", "c", "d"],
                "alternativa_correta": numero,
            }
            for numero in (1, 2, 3)
        ],
    )

    lida = _missao_das_minhas_trilhas(cliente, cabecalhos, trilha.id, missao.id)

    assert lida["tipo_do_desafio_de_desbloqueio"] == "quiz"
    perguntas = lida["perguntas_do_desbloqueio"]
    assert [pergunta["ordem"] for pergunta in perguntas] == [1, 2, 3]
    assert [pergunta["enunciado"] for pergunta in perguntas] == [
        "Pergunta 1?",
        "Pergunta 2?",
        "Pergunta 3?",
    ]
    assert [pergunta["alternativa_correta"] for pergunta in perguntas] == [1, 2, 3]
    assert all(pergunta["id"] for pergunta in perguntas)


def test_minhas_trilhas_devolvem_a_referencia_da_imagem_de_cada_pergunta(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    sessao,
):
    from nucleo.trilhas.regra import perguntas_do_desbloqueio, referencia_da_imagem_da_pergunta

    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}
    _declarar_quiz(
        cliente,
        cabecalhos,
        missao.id,
        [
            {
                "enunciado": "Com imagem?",
                "alternativas": ["a", "b", "c", "d"],
                "alternativa_correta": 1,
            },
            {
                "enunciado": "Sem imagem?",
                "alternativas": ["a", "b", "c", "d"],
                "alternativa_correta": 2,
            },
        ],
    )
    primeira = perguntas_do_desbloqueio(sessao, missao_id=missao.id)[0]
    primeira.imagem_referencia = referencia_da_imagem_da_pergunta(primeira)
    primeira.imagem_tipo = "image/png"
    primeira.imagem_tamanho = 1024
    sessao.commit()

    lida = _missao_das_minhas_trilhas(cliente, cabecalhos, trilha.id, missao.id)

    perguntas = lida["perguntas_do_desbloqueio"]
    assert perguntas[0]["imagem_referencia"] == f"perguntas-do-desbloqueio/{primeira.id}/imagem"
    assert perguntas[1]["imagem_referencia"] is None


def test_minhas_trilhas_nao_devolvem_pergunta_substituida(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}
    _declarar_quiz(
        cliente,
        cabecalhos,
        missao.id,
        [
            {
                "enunciado": "A primeira geração.",
                "alternativas": ["a", "b", "c", "d"],
                "alternativa_correta": 1,
            }
        ],
    )
    _declarar_quiz(
        cliente,
        cabecalhos,
        missao.id,
        [
            {
                "enunciado": "A segunda geração.",
                "alternativas": ["a", "b", "c", "d"],
                "alternativa_correta": 4,
            }
        ],
    )

    lida = _missao_das_minhas_trilhas(cliente, cabecalhos, trilha.id, missao.id)

    perguntas = lida["perguntas_do_desbloqueio"]
    assert [pergunta["enunciado"] for pergunta in perguntas] == ["A segunda geração."]


def test_minhas_trilhas_devolvem_o_enunciado_do_desafio_pratico(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    criar_atividade,
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    marcada = criar_atividade(missao, mestre, titulo="Monte o robô e mostre ao Mestre.")
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}
    resposta = cliente.post(
        f"/v1/missoes/{missao.id}/desbloqueio",
        json={
            "tipo": "pratico",
            "atividade_do_pratico_id": str(marcada.id),
            "forma_de_comprovacao": "video",
            "criterio_de_aceite": "No vídeo aparece só o robô, nunca o rosto da criança.",
            "titulo_curto": "Robô de sucata",
        },
        headers=cabecalhos,
    )
    assert resposta.status_code == 200

    lida = _missao_das_minhas_trilhas(cliente, cabecalhos, trilha.id, missao.id)

    assert lida["tipo_do_desafio_de_desbloqueio"] == "pratico"
    assert lida["desafio_de_desbloqueio_enunciado"] == "Monte o robô e mostre ao Mestre."
    assert lida["perguntas_do_desbloqueio"] == []
    # Os três do prático voltam ao Mestre autor pela mesma leitura, senão o
    # formulário renasce vazio (`RF-09-129` a `RF-09-131`).
    assert lida["desafio_pratico_forma_de_comprovacao"] == "video"
    assert (
        lida["desafio_pratico_criterio_de_aceite"]
        == "No vídeo aparece só o robô, nunca o rosto da criança."
    )
    assert lida["desafio_pratico_titulo_curto"] == "Robô de sucata"


def test_o_pratico_sem_os_tres_campos_e_recusado_pela_rota(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    criar_atividade,
):
    """`RN-09-50`: a recusa é por campo e vem da regra, não do schema — é ela
    que a App 09 mostra ao Mestre no bloco do desafio."""
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    marcada = criar_atividade(missao, mestre)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}

    resposta = cliente.post(
        f"/v1/missoes/{missao.id}/desbloqueio",
        json={"tipo": "pratico", "atividade_do_pratico_id": str(marcada.id)},
        headers=cabecalhos,
    )

    assert resposta.status_code == 422
    assert resposta.json()["campo"] == "forma_de_comprovacao"
    assert (
        _missao_das_minhas_trilhas(cliente, cabecalhos, trilha.id, missao.id)[
            "tipo_do_desafio_de_desbloqueio"
        ]
        is None
    )


def test_o_quiz_devolve_os_tres_campos_do_pratico_nulos(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}
    _declarar_quiz(
        cliente,
        cabecalhos,
        missao.id,
        [{"enunciado": "Qual?", "alternativas": ["a", "b", "c", "d"], "alternativa_correta": 1}],
    )

    lida = _missao_das_minhas_trilhas(cliente, cabecalhos, trilha.id, missao.id)

    assert lida["desafio_pratico_forma_de_comprovacao"] is None
    assert lida["desafio_pratico_criterio_de_aceite"] is None
    assert lida["desafio_pratico_titulo_curto"] is None


def test_o_guerreiro_inscrito_le_a_forma_e_o_criterio_do_pratico(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    criar_atividade,
):
    """É da leitura do percurso que o Guerreiro(a) sabe o que entregar e sob
    que critério será julgado (`RF-09-129`, `RF-09-130`)."""
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    missao = criar_missao(trilha, mestre)
    marcada = criar_atividade(missao, mestre, titulo="Monte o robô e mostre ao Mestre.")
    token_do_mestre, _ = criar_sessao_de_teste(mestre)
    cabecalhos_do_mestre = {
        "X-Chave-Aplicacao": chave,
        "Authorization": f"Bearer {token_do_mestre}",
    }
    assert (
        cliente.post(
            f"/v1/missoes/{missao.id}/desbloqueio",
            json={
                "tipo": "pratico",
                "atividade_do_pratico_id": str(marcada.id),
                "forma_de_comprovacao": "imagem",
                "criterio_de_aceite": "Na foto aparece só o robô, nunca o rosto da criança.",
                "titulo_curto": "Robô de sucata",
            },
            headers=cabecalhos_do_mestre,
        ).status_code
        == 200
    )

    guerreiro = criar_persona(Papel.guerreiro)
    token_do_guerreiro, _ = criar_sessao_de_teste(guerreiro)
    cabecalhos_do_guerreiro = {
        "X-Chave-Aplicacao": chave,
        "Authorization": f"Bearer {token_do_guerreiro}",
    }
    assert (
        cliente.post(
            f"/v1/eu/trilhas/{trilha.id}/inscricao", headers=cabecalhos_do_guerreiro
        ).status_code
        == 201
    )

    resposta = cliente.get(
        f"/v1/eu/trilhas/{trilha.id}/missoes/{missao.posicao}",
        headers=cabecalhos_do_guerreiro,
    )

    assert resposta.status_code == 200
    desafio = resposta.json()["desafio_de_desbloqueio"]
    assert desafio["forma_de_comprovacao"] == "imagem"
    assert desafio["criterio_de_aceite"] == ("Na foto aparece só o robô, nunca o rosto da criança.")
    assert desafio["titulo_curto"] == "Robô de sucata"


def test_minhas_trilhas_distinguem_missao_sem_desafio(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}

    lida = _missao_das_minhas_trilhas(cliente, cabecalhos, trilha.id, missao.id)

    assert lida["tipo_do_desafio_de_desbloqueio"] is None
    assert lida["desafio_de_desbloqueio_enunciado"] is None
    assert lida["perguntas_do_desbloqueio"] == []


def test_minhas_trilhas_devolvem_o_conteudo_ja_gravado(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    criar_conteudo_da_missao,
):
    """`RF-09-14`, `RF-09-15`: o Mestre autor relê, em qualquer sessão, o
    conteúdo já gravado — antes desta change a leitura das trilhas próprias
    nunca chamava `consultar_conteudos_da_missao`."""
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    criar_conteudo_da_missao(
        missao,
        mestre,
        tipo=TipoDeConteudo.texto,
        ordem=1,
        corpo="Trecho citado de outro autor.",
        autoria=AutoriaDoConteudo.terceiro,
        fonte="Autor Exemplo, 2020.",
    )
    criar_conteudo_da_missao(
        missao,
        mestre,
        tipo=TipoDeConteudo.imagem,
        ordem=2,
        corpo=None,
        referencia="conteudos/algum-id/arquivo",
        tamanho=1024,
    )
    criar_conteudo_da_missao(
        missao,
        mestre,
        tipo=TipoDeConteudo.video,
        ordem=3,
        corpo=None,
        referencia=None,
    )
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}

    lida = _missao_das_minhas_trilhas(cliente, cabecalhos, trilha.id, missao.id)

    conteudos = lida["conteudos"]
    assert [conteudo["tipo"] for conteudo in conteudos] == ["texto", "imagem", "video"]
    assert conteudos[0]["fonte"] == "Autor Exemplo, 2020."
    assert conteudos[1]["referencia"] == "conteudos/algum-id/arquivo"
    # Envio ainda não confirmado: sem referência de arquivo (`design.md`).
    assert conteudos[2]["referencia"] is None


def test_minhas_trilhas_sem_conteudo_saem_com_lista_vazia(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}

    lida = _missao_das_minhas_trilhas(cliente, cabecalhos, trilha.id, missao.id)

    assert lida["conteudos"] == []
    assert lida["bibliografia"] == []


def test_minhas_trilhas_devolvem_a_bibliografia_ja_gravada(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    criar_bibliografia_da_missao,
    criar_comunidade,
    criar_ponto_de_apoio,
    criar_item_patrimonial,
    criar_tipo_de_recurso,
    criar_lancamento,
    criar_aporte,
):
    """`RF-09-21` a `RF-09-23`: a bibliografia sai sem `ponto_de_apoio_id` —
    o Mestre não lê como Guerreiro(a) de um ponto de apoio —, então
    `disponivel` vem sempre indeterminado, e o crédito ao Apoiador segue
    resolvido quando o exemplar tem aporte de origem (design — decisão 2)."""
    chave, _ = criar_chave()
    admin = criar_persona(Papel.admin)
    apoiador = criar_persona(Papel.apoiador)
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    ponto_de_apoio = criar_ponto_de_apoio(admin, criar_comunidade())
    tipo = criar_tipo_de_recurso(admin, finalidade="recompensa")
    lancamento = criar_lancamento(admin, tipo, ponto_de_apoio)
    aporte = criar_aporte(admin, apoiador, tipo, ponto_de_apoio, lancamento)
    item_com_aporte = criar_item_patrimonial(
        admin, ponto_de_apoio, aporte_de_origem=aporte, numero_de_tombo="0001"
    )
    item_sem_aporte = criar_item_patrimonial(
        admin, ponto_de_apoio, aporte_de_origem=None, numero_de_tombo="0002"
    )
    criar_bibliografia_da_missao(
        missao, mestre, titulo="Com exemplar", item_patrimonial=item_com_aporte
    )
    criar_bibliografia_da_missao(
        missao, mestre, titulo="Sem exemplar", item_patrimonial=item_sem_aporte
    )
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}

    lida = _missao_das_minhas_trilhas(cliente, cabecalhos, trilha.id, missao.id)

    bibliografia = lida["bibliografia"]
    assert [entrada["titulo"] for entrada in bibliografia] == ["Com exemplar", "Sem exemplar"]
    # `item_patrimonial_id` sustenta a tela do Mestre decidir se mostra
    # disponibilidade e crédito (`Bibliografia.tsx`); sem ele, uma entrada
    # vinculada pareceria sem exemplar algum (conserto de
    # `2026-09-15-leitura-de-conteudo-e-bibliografia-pelo-mestre`).
    assert bibliografia[0]["item_patrimonial_id"] == str(item_com_aporte.id)
    assert bibliografia[0]["disponivel"] is None
    assert bibliografia[0]["apoiador_nome"] == apoiador.nome
    assert bibliografia[1]["item_patrimonial_id"] == str(item_sem_aporte.id)
    assert bibliografia[1]["disponivel"] is None
    assert bibliografia[1]["apoiador_nome"] is None


def _leitura_do_guerreiro(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    *,
    e_sondagem,
):
    """Missão com quiz declarado pelo Mestre autor e lida no percurso por um
    Guerreiro(a) inscrito; devolve as perguntas da leitura dele."""
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    missao = criar_missao(trilha, mestre, e_sondagem=e_sondagem)
    token_do_mestre, _ = criar_sessao_de_teste(mestre)
    cabecalhos_do_mestre = {
        "X-Chave-Aplicacao": chave,
        "Authorization": f"Bearer {token_do_mestre}",
    }
    _declarar_quiz(
        cliente,
        cabecalhos_do_mestre,
        missao.id,
        [
            {
                "enunciado": "Qual delas?",
                "alternativas": ["a", "b", "c", "d"],
                "alternativa_correta": 3,
            }
        ],
    )

    guerreiro = criar_persona(Papel.guerreiro)
    token_do_guerreiro, _ = criar_sessao_de_teste(guerreiro)
    cabecalhos_do_guerreiro = {
        "X-Chave-Aplicacao": chave,
        "Authorization": f"Bearer {token_do_guerreiro}",
    }
    assert (
        cliente.post(
            f"/v1/eu/trilhas/{trilha.id}/inscricao", headers=cabecalhos_do_guerreiro
        ).status_code
        == 201
    )

    resposta = cliente.get(
        f"/v1/eu/trilhas/{trilha.id}/missoes/{missao.posicao}",
        headers=cabecalhos_do_guerreiro,
    )

    assert resposta.status_code == 200
    return resposta.json()["desafio_de_desbloqueio"]["perguntas"]


def test_a_alternativa_correta_nao_sai_na_leitura_do_guerreiro(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
):
    """No desafio de desbloqueio, a leitura do percurso nunca traz a
    alternativa correta (`RF-09-118`, `RF-05-89`, `RN-05-57`)."""
    perguntas = _leitura_do_guerreiro(
        cliente,
        criar_chave,
        criar_persona,
        criar_sessao_de_teste,
        criar_trilha,
        criar_missao,
        e_sondagem=False,
    )
    assert perguntas and all("alternativa_correta" not in pergunta for pergunta in perguntas)


def test_a_pergunta_da_sondagem_traz_a_correta_ao_guerreiro(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
):
    """Só na sondagem a leitura do percurso traz a alternativa correta, para o
    retorno por pergunta (`RN-05-57`, `RF-05-99`)."""
    perguntas = _leitura_do_guerreiro(
        cliente,
        criar_chave,
        criar_persona,
        criar_sessao_de_teste,
        criar_trilha,
        criar_missao,
        e_sondagem=True,
    )
    assert [pergunta["alternativa_correta"] for pergunta in perguntas] == [3]
    assert perguntas[0]["alternativas"] == ["a", "b", "c", "d"]


# --- Conserto: a culminância volta ao Mestre autor (`RF-09-29`, `RF-09-30`,
# `RF-09-04`) -------------------------------------------------------------


def test_leitura_do_mestre_devolve_a_culminancia_declarada(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_culminancia
):
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    criar_culminancia(trilha, mestre)
    chave, _ = criar_chave()
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.get(
        "/v1/trilhas/minhas",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 200
    culminancia = next(
        item["culminancia"] for item in resposta.json() if item["id"] == str(trilha.id)
    )
    assert culminancia["descricao"] == "Um robô de sucata que resolva um problema do bairro."
    assert culminancia["modalidade"] == "em_equipe"
    assert culminancia["criterio_de_validacao"] == "Funciona e resolve o problema declarado."


def test_trilha_sem_culminancia_volta_com_culminancia_nula(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha
):
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    chave, _ = criar_chave()
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.get(
        "/v1/trilhas/minhas",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 200
    item = next(item for item in resposta.json() if item["id"] == str(trilha.id))
    # A ausência é dita, não omitida: a chave existe e vale `None`.
    assert "culminancia" in item
    assert item["culminancia"] is None


def test_culminancia_volta_em_trilha_ainda_em_rascunho(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_culminancia
):
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    assert trilha.situacao == SituacaoDaTrilha.rascunho
    criar_culminancia(trilha, mestre, descricao="Uma horta que alimente a escola.")
    chave, _ = criar_chave()
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.get(
        "/v1/trilhas/minhas",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    item = next(item for item in resposta.json() if item["id"] == str(trilha.id))
    assert item["culminancia"]["descricao"] == "Uma horta que alimente a escola."


def test_culminancia_de_outro_mestre_nao_sai_na_leitura(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_culminancia
):
    mestre = criar_persona(Papel.mestre)
    outro = criar_persona(Papel.mestre)
    trilha_alheia = criar_trilha(outro)
    criar_culminancia(trilha_alheia, outro)
    chave, _ = criar_chave()
    token, _ = criar_sessao_de_teste(mestre)

    resposta = cliente.get(
        "/v1/trilhas/minhas",
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert all(item["id"] != str(trilha_alheia.id) for item in resposta.json())


# `RF-09-127`, `RF-09-128`, `RN-09-48`, `RN-09-49`: as três portas da fatia 25
# pela rota — cenários dos deltas `atividade-de-trilha`.


def _atividade_pela_rota(cliente, chave, token, missao_id):
    resposta = cliente.post(
        f"/v1/missoes/{missao_id}/atividades",
        json={
            "titulo": "Montagem do robô",
            "modalidade": "individual",
            "formato": "presencial",
            "natureza": "construcao",
            "producao_esperada": "Construir o próprio robô.",
        },
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )
    assert resposta.status_code == 201
    return resposta.json()["id"]


def test_mestre_autor_corrige_atividade_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)
    id_da_atividade = _atividade_pela_rota(cliente, chave, token, missao.id)

    resposta = cliente.patch(
        f"/v1/atividades/{id_da_atividade}",
        json={"titulo": "Montagem da ponte", "descricao": "Em dupla."},
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 200
    corpo = resposta.json()
    assert corpo["titulo"] == "Montagem da ponte"
    assert corpo["descricao"] == "Em dupla."
    assert corpo["natureza"] == "construcao"


def test_correcao_que_declara_natureza_e_recusada_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)
    id_da_atividade = _atividade_pela_rota(cliente, chave, token, missao.id)

    resposta = cliente.patch(
        f"/v1/atividades/{id_da_atividade}",
        json={"natureza": "competicao ao vivo"},
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 422


def test_correcao_que_declara_aula_e_recusada_pela_rota(
    cliente,
    criar_chave,
    criar_persona,
    criar_sessao_de_teste,
    criar_trilha,
    criar_missao,
    criar_comunidade,
    criar_aula,
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    aula = criar_aula(mestre, criar_comunidade())
    token, _ = criar_sessao_de_teste(mestre)
    id_da_atividade = _atividade_pela_rota(cliente, chave, token, missao.id)

    resposta = cliente.patch(
        f"/v1/atividades/{id_da_atividade}",
        json={"aula_id": str(aula.id)},
        headers={"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"},
    )

    assert resposta.status_code == 422


def test_atividade_removida_sai_da_trilha_do_mestre(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}
    id_da_atividade = _atividade_pela_rota(cliente, chave, token, missao.id)

    remocao = cliente.delete(f"/v1/atividades/{id_da_atividade}", headers=cabecalhos)
    assert remocao.status_code == 204

    minhas = cliente.get("/v1/trilhas/minhas", headers=cabecalhos)
    assert minhas.status_code == 200
    missoes = minhas.json()[0]["missoes"]
    assert missoes[0]["atividades"] == []


def test_fatos_da_atividade_pela_rota(
    cliente, criar_chave, criar_persona, criar_sessao_de_teste, criar_trilha, criar_missao
):
    chave, _ = criar_chave()
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    token, _ = criar_sessao_de_teste(mestre)
    cabecalhos = {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}
    id_da_atividade = _atividade_pela_rota(cliente, chave, token, missao.id)

    resposta = cliente.get(f"/v1/atividades/{id_da_atividade}/fatos", headers=cabecalhos)

    assert resposta.status_code == 200
    assert resposta.json() == {
        "resultados": 0,
        "producoes": 0,
        "partidas_de_quiz": 0,
        "partidas_abertas": 0,
        "ocorrencias_de_conduta": 0,
        "equipes_com_ela_corrente": 0,
    }
