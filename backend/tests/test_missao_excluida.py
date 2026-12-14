"""Fatia 29 do PRD-09: a missão se exclui por carimbo, em qualquer situação da
trilha e só pelo Mestre autor; as seguintes sobem; as atividades saem junto; a
exclusão que quebra trava de trilha publicada a despublica; nenhum fato novo
nasce sobre a carimbada, e os gravados ficam (`RF-09-138`, `RN-09-47`,
`RN-09-56`, `RN-09-58` a `RN-09-60`)."""

from datetime import UTC, datetime

import pytest

from nucleo.coletas.modelo import OrigemDoRegistro, RegistroDeColeta, SerieDeColeta
from nucleo.coletas.regra import (
    abrir_serie_de_coleta,
    consultar_desafios_disponiveis,
    gravar_registro_de_coleta,
)
from nucleo.comunidades.modelo import ComunidadeVirtual, VinculoJogador
from nucleo.equipes.modelo import Equipe
from nucleo.erros import ErroDeValidacao, NaoEncontrado, PermissaoNegada
from nucleo.locais.modelo import ORDEM_DOS_NIVEIS, NivelDoLocal
from nucleo.personas.modelo import Papel
from nucleo.pontuacao.modelo import PontoRegular
from nucleo.quiz.modelo import PartidaDeQuiz, SituacaoDaPartida
from nucleo.resultados.modelo import DesfechoDoResultado, Resultado
from nucleo.trilhas.modelo import (
    Atividade,
    DesbloqueioDaMissao,
    Missao,
    SituacaoDaTrilha,
    Trilha,
)
from nucleo.trilhas.regra import (
    consultar_progresso,
    declarar_desafio_de_desbloqueio,
    derivar_percurso,
    duplicar_trilha,
    excluir_missao,
    inscrever_na_trilha,
    julgar_desafio_pratico,
    listar_desbloqueios_praticos_pendentes,
    mover_missao,
    publicar_trilha,
    submeter_desafio_de_desbloqueio,
)
from nucleo.trilhas.regra import criar_missao as criar_missao_pela_regra
from tests.conftest import atividade_para_o_pratico, aula_na_comunidade_do_guerreiro


def _cabecalhos(criar_chave, criar_sessao_de_teste, persona):
    chave, _ = criar_chave()
    token, _ = criar_sessao_de_teste(persona)
    return {"X-Chave-Aplicacao": chave, "Authorization": f"Bearer {token}"}


def _quatro_missoes(criar_trilha, criar_missao, mestre, situacao=SituacaoDaTrilha.rascunho):
    trilha = criar_trilha(mestre, situacao=situacao)
    missoes = [
        criar_missao(trilha, mestre, titulo=f"Missão {posicao}", posicao=posicao)
        for posicao in (1, 2, 3, 4)
    ]
    return trilha, missoes


def _trilha_publicavel(
    criar_trilha,
    criar_missao,
    criar_desafio_de_coleta,
    criar_culminancia,
    mestre,
    situacao=SituacaoDaTrilha.publicada,
):
    trilha = criar_trilha(mestre, situacao=situacao)
    sondagem = criar_missao(trilha, mestre, titulo="Sondagem", posicao=1, e_sondagem=True)
    coleta = criar_missao(trilha, mestre, titulo="Coleta", posicao=2)
    comum = criar_missao(trilha, mestre, titulo="Comum", posicao=3)
    criar_desafio_de_coleta(coleta, mestre)
    criar_culminancia(trilha, mestre)
    return trilha, sondagem, coleta, comum


def _declarar_pratico(sessao, mestre, missao):
    return declarar_desafio_de_desbloqueio(
        sessao,
        operador=mestre,
        missao=missao,
        tipo="pratico",
        atividade_do_pratico_id=atividade_para_o_pratico(sessao, missao, mestre).id,
        forma_de_comprovacao="texto",
        criterio_de_aceite="Conte em poucas linhas o que montou.",
        titulo_curto="Robô de sucata",
    )


def _resultado(sessao, mestre, guerreiro, atividade, aula) -> Resultado:
    resultado = Resultado(
        guerreiro_id=guerreiro.id,
        atividade_id=atividade.id,
        aula_id=aula.id,
        producao="Robô montado.",
        desfecho=DesfechoDoResultado.realizada,
        momento_do_fato=datetime.now(UTC),
        autor_id=mestre.id,
        papel_do_autor=mestre.papel.value,
    )
    sessao.add(resultado)
    sessao.commit()
    return resultado


# --- Exclusão e posições (`RF-09-138`, `RN-09-56`, `RN-09-58`) -------------


@pytest.mark.parametrize("situacao", [SituacaoDaTrilha.rascunho, SituacaoDaTrilha.publicada])
def test_a_missao_excluida_e_carimbada_e_sai_da_trilha(
    sessao, criar_persona, criar_trilha, criar_missao, situacao
):
    mestre = criar_persona(Papel.mestre)
    trilha, (m1, m2, m3, m4) = _quatro_missoes(criar_trilha, criar_missao, mestre, situacao)

    subidas = excluir_missao(sessao, operador=mestre, missao=m2)
    sessao.commit()

    assert m2.removida_em is not None
    assert sessao.get(Missao, m2.id) is not None
    assert [missao.id for missao in subidas] == [m3.id, m4.id]
    assert (m1.posicao, m3.posicao, m4.posicao) == (1, 2, 3)
    assert sessao.get(Trilha, trilha.id).situacao == situacao


def test_outro_mestre_e_admin_nao_excluem(sessao, criar_persona, criar_trilha, criar_missao):
    mestre = criar_persona(Papel.mestre)
    _, (_, m2, _, _) = _quatro_missoes(criar_trilha, criar_missao, mestre)

    for operador in (criar_persona(Papel.mestre), criar_persona(Papel.admin)):
        with pytest.raises(PermissaoNegada):
            excluir_missao(sessao, operador=operador, missao=m2)
        sessao.rollback()
    assert sessao.get(Missao, m2.id).removida_em is None


def test_missao_ja_excluida_responde_404_na_autoria(
    sessao, criar_persona, criar_trilha, criar_missao
):
    mestre = criar_persona(Papel.mestre)
    _, (_, m2, _, _) = _quatro_missoes(criar_trilha, criar_missao, mestre)
    excluir_missao(sessao, operador=mestre, missao=m2)
    sessao.commit()

    with pytest.raises(NaoEncontrado):
        excluir_missao(sessao, operador=mestre, missao=m2)
    with pytest.raises(NaoEncontrado):
        mover_missao(sessao, operador=mestre, missao=m2, direcao="cima")


def test_a_posicao_liberada_volta_a_ser_usavel(sessao, criar_persona, criar_trilha, criar_missao):
    mestre = criar_persona(Papel.mestre)
    trilha, (_, _, _, m4) = _quatro_missoes(criar_trilha, criar_missao, mestre)
    excluir_missao(sessao, operador=mestre, missao=m4)
    sessao.commit()

    nova = criar_missao_pela_regra(
        sessao,
        operador=mestre,
        trilha=trilha,
        titulo="Nova quarta",
        posicao=4,
        nivel_de_dificuldade=1,
        obrigatoria=True,
        etapa_do_ciclo="desenvolvimento",
    )
    sessao.commit()
    assert nova.posicao == 4


def test_nova_sondagem_depois_de_excluir_a_antiga(
    sessao, criar_persona, criar_trilha, criar_missao
):
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    sondagem = criar_missao(trilha, mestre, posicao=1, e_sondagem=True)
    excluir_missao(sessao, operador=mestre, missao=sondagem)
    sessao.commit()

    nova = criar_missao_pela_regra(
        sessao,
        operador=mestre,
        trilha=trilha,
        titulo="Nova sondagem",
        posicao=1,
        nivel_de_dificuldade=1,
        obrigatoria=True,
        etapa_do_ciclo="abertura",
        e_sondagem=True,
    )
    sessao.commit()
    assert nova.e_sondagem is True


def test_rota_exclui_e_a_autoria_sobre_a_carimbada_e_404(
    cliente,
    sessao,
    criar_chave,
    criar_sessao_de_teste,
    criar_persona,
    criar_trilha,
    criar_missao,
):
    mestre = criar_persona(Papel.mestre)
    trilha, (_, m2, m3, _) = _quatro_missoes(criar_trilha, criar_missao, mestre)
    cabecalhos = _cabecalhos(criar_chave, criar_sessao_de_teste, mestre)

    resposta = cliente.delete(f"/v1/missoes/{m2.id}", headers=cabecalhos)
    assert resposta.status_code == 200
    corpo = resposta.json()
    assert [(item["id"], item["posicao"]) for item in corpo["missoes"]][0] == (str(m3.id), 2)
    assert corpo["situacao_da_trilha"] == "rascunho"

    assert cliente.delete(f"/v1/missoes/{m2.id}", headers=cabecalhos).status_code == 404
    conteudo = cliente.post(
        f"/v1/missoes/{m2.id}/conteudos",
        json={"tipo": "texto", "corpo": "Novo.", "autoria": "Mestre"},
        headers=cabecalhos,
    )
    assert conteudo.status_code == 404
    assert (
        cliente.patch(
            f"/v1/missoes/{m2.id}", json={"titulo": "Outro"}, headers=cabecalhos
        ).status_code
        == 404
    )

    minhas = cliente.get("/v1/trilhas/minhas", headers=cabecalhos).json()
    da_trilha = next(item for item in minhas if item["id"] == str(trilha.id))
    assert str(m2.id) not in {missao["id"] for missao in da_trilha["missoes"]}


def test_rota_recusa_o_admin(
    cliente, criar_chave, criar_sessao_de_teste, criar_persona, criar_trilha, criar_missao
):
    mestre = criar_persona(Papel.mestre)
    _, (_, m2, _, _) = _quatro_missoes(criar_trilha, criar_missao, mestre)
    cabecalhos = _cabecalhos(criar_chave, criar_sessao_de_teste, criar_persona(Papel.admin))

    assert cliente.delete(f"/v1/missoes/{m2.id}", headers=cabecalhos).status_code == 403


def test_a_duplicacao_nao_copia_a_missao_excluida(
    sessao, criar_persona, criar_trilha, criar_missao
):
    mestre = criar_persona(Papel.mestre)
    trilha, (_, m2, _, _) = _quatro_missoes(
        criar_trilha, criar_missao, mestre, SituacaoDaTrilha.publicada
    )
    excluir_missao(sessao, operador=mestre, missao=m2)
    sessao.commit()

    copia = duplicar_trilha(sessao, trilha, operador=criar_persona(Papel.mestre))
    sessao.commit()

    titulos = [m.titulo for m in sessao.query(Missao).filter_by(trilha_id=copia.id)]
    assert sorted(titulos) == ["Missão 1", "Missão 3", "Missão 4"]


# --- Cascata e despublicação (`RN-09-47`, `RN-09-58`, `RN-09-59`) ----------


def test_as_atividades_saem_com_a_missao_e_o_resultado_fica(
    sessao,
    criar_persona,
    criar_trilha,
    criar_missao,
    criar_atividade,
    criar_comunidade,
    criar_aula,
    criar_equipe,
):
    mestre = criar_persona(Papel.mestre)
    guerreiro = criar_persona(Papel.guerreiro)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    aula = criar_aula(mestre, criar_comunidade())
    lancada = criar_atividade(missao, mestre)
    corrente = criar_atividade(missao, mestre, titulo="Corrente")
    resultado = _resultado(sessao, mestre, guerreiro, lancada, aula)
    equipe = criar_equipe(guerreiro, aula=aula)
    equipe.atividade_corrente_id = corrente.id
    sessao.commit()

    excluir_missao(sessao, operador=mestre, missao=missao)
    sessao.commit()
    sessao.refresh(equipe)

    assert sessao.get(Atividade, lancada.id).removida_em is not None
    assert sessao.get(Atividade, corrente.id).removida_em is not None
    assert sessao.get(Resultado, resultado.id).atividade_id == lancada.id
    assert sessao.get(Equipe, equipe.id).atividade_corrente_id is None


def test_partida_aberta_impede_a_exclusao(
    sessao,
    criar_persona,
    criar_trilha,
    criar_missao,
    criar_atividade,
    criar_comunidade,
    criar_aula,
):
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre)
    missao = criar_missao(trilha, mestre)
    atividade = criar_atividade(missao, mestre, natureza="competicao_ao_vivo")
    aula = criar_aula(mestre, criar_comunidade())
    sessao.add(
        PartidaDeQuiz(
            aula_id=aula.id,
            atividade_id=atividade.id,
            situacao=SituacaoDaPartida.aberta,
            autor_id=mestre.id,
            papel_do_autor=mestre.papel.value,
        )
    )
    sessao.commit()

    with pytest.raises(ErroDeValidacao) as excinfo:
        excluir_missao(sessao, operador=mestre, missao=missao)
    assert "partida" in excinfo.value.mensagem
    sessao.rollback()
    assert sessao.get(Missao, missao.id).removida_em is None
    assert sessao.get(Atividade, atividade.id).removida_em is None


@pytest.mark.parametrize("alvo", ["sondagem", "coleta"])
def test_excluir_a_trava_despublica_com_o_mestre_como_autor(
    sessao,
    criar_persona,
    criar_trilha,
    criar_missao,
    criar_desafio_de_coleta,
    criar_culminancia,
    alvo,
):
    mestre = criar_persona(Papel.mestre)
    trilha, sondagem, coleta, _ = _trilha_publicavel(
        criar_trilha, criar_missao, criar_desafio_de_coleta, criar_culminancia, mestre
    )
    missao = sondagem if alvo == "sondagem" else coleta

    excluir_missao(sessao, operador=mestre, missao=missao)
    sessao.commit()

    assert trilha.situacao == SituacaoDaTrilha.despublicada
    assert trilha.autor_da_situacao_id == mestre.id
    assert trilha.motivo_da_situacao.startswith(f'A exclusão da missão "{missao.titulo}"')
    trava = "sondagem" if alvo == "sondagem" else "coleta"
    assert trava in trilha.motivo_da_situacao


def test_missao_comum_e_rascunho_nao_mudam_a_situacao(
    sessao,
    criar_persona,
    criar_trilha,
    criar_missao,
    criar_desafio_de_coleta,
    criar_culminancia,
):
    mestre = criar_persona(Papel.mestre)
    publicada, _, _, comum = _trilha_publicavel(
        criar_trilha, criar_missao, criar_desafio_de_coleta, criar_culminancia, mestre
    )
    rascunho, sondagem, _, _ = _trilha_publicavel(
        criar_trilha,
        criar_missao,
        criar_desafio_de_coleta,
        criar_culminancia,
        mestre,
        situacao=SituacaoDaTrilha.rascunho,
    )

    excluir_missao(sessao, operador=mestre, missao=comum)
    excluir_missao(sessao, operador=mestre, missao=sondagem)
    sessao.commit()

    assert publicada.situacao == SituacaoDaTrilha.publicada
    assert rascunho.situacao == SituacaoDaTrilha.rascunho


def test_coleta_so_em_missao_excluida_nao_satisfaz_a_trava(
    sessao,
    criar_persona,
    criar_trilha,
    criar_missao,
    criar_desafio_de_coleta,
    criar_culminancia,
):
    mestre = criar_persona(Papel.mestre)
    trilha, _, coleta, _ = _trilha_publicavel(
        criar_trilha,
        criar_missao,
        criar_desafio_de_coleta,
        criar_culminancia,
        mestre,
        situacao=SituacaoDaTrilha.rascunho,
    )
    excluir_missao(sessao, operador=mestre, missao=coleta)
    sessao.commit()

    with pytest.raises(ErroDeValidacao) as excinfo:
        publicar_trilha(sessao, trilha, operador=mestre)
    assert "coleta" in excinfo.value.mensagem


# --- Execução e fatos (`RN-09-58`, `RN-09-60`) -----------------------------


def test_o_percurso_e_o_progresso_ignoram_a_excluida(
    sessao, criar_persona, criar_trilha, criar_missao, criar_desbloqueio_da_missao
):
    mestre = criar_persona(Papel.mestre)
    guerreiro = criar_persona(Papel.guerreiro)
    trilha, (m1, m2, m3, m4) = _quatro_missoes(
        criar_trilha, criar_missao, mestre, SituacaoDaTrilha.publicada
    )
    inscrever_na_trilha(sessao, guerreiro=guerreiro, trilha=trilha)
    desbloqueio = criar_desbloqueio_da_missao(guerreiro, m1)

    excluir_missao(sessao, operador=mestre, missao=m2)
    sessao.commit()

    percurso = derivar_percurso(sessao, guerreiro_id=guerreiro.id, trilha_id=trilha.id)
    assert [item.missao.id for item in percurso] == [m1.id, m3.id, m4.id]
    assert next(item for item in percurso if item.e_proxima).missao.id == m3.id

    progresso = next(
        item
        for item in consultar_progresso(sessao, guerreiro_id=guerreiro.id)
        if item.trilha.id == trilha.id
    )
    assert progresso.obrigatorias_totais == 3
    assert sessao.get(DesbloqueioDaMissao, desbloqueio.id).cumpriu is True


def test_o_desbloqueio_cumprido_da_excluida_fica_gravado(
    sessao, criar_persona, criar_trilha, criar_missao, criar_desbloqueio_da_missao
):
    mestre = criar_persona(Papel.mestre)
    guerreiro = criar_persona(Papel.guerreiro)
    trilha, (m1, _, _, _) = _quatro_missoes(
        criar_trilha, criar_missao, mestre, SituacaoDaTrilha.publicada
    )
    desbloqueio = criar_desbloqueio_da_missao(guerreiro, m1)

    excluir_missao(sessao, operador=mestre, missao=m1)
    sessao.commit()

    assert sessao.get(DesbloqueioDaMissao, desbloqueio.id).missao_id == m1.id


def test_submissao_em_missao_excluida_e_recusada(sessao, criar_persona, criar_trilha, criar_missao):
    mestre = criar_persona(Papel.mestre)
    guerreiro = criar_persona(Papel.guerreiro)
    trilha = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    missao = criar_missao(trilha, mestre)
    _declarar_pratico(sessao, mestre, missao)
    inscrever_na_trilha(sessao, guerreiro=guerreiro, trilha=trilha)
    excluir_missao(sessao, operador=mestre, missao=missao)
    sessao.commit()

    with pytest.raises(ErroDeValidacao) as excinfo:
        submeter_desafio_de_desbloqueio(
            sessao, guerreiro=guerreiro, missao=missao, comprovacao="Montei o robô."
        )
    assert excinfo.value.campo == "missao_id"
    sessao.rollback()
    assert sessao.query(DesbloqueioDaMissao).filter_by(missao_id=missao.id).count() == 0


def test_producao_em_missao_excluida_e_recusada(
    cliente,
    sessao,
    criar_chave,
    criar_sessao_de_teste,
    criar_persona,
    criar_trilha,
    criar_missao,
    criar_atividade,
):
    mestre = criar_persona(Papel.mestre)
    guerreiro = criar_persona(Papel.guerreiro)
    trilha = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    missao = criar_missao(trilha, mestre)
    atividade = criar_atividade(missao, mestre)
    inscrever_na_trilha(sessao, guerreiro=guerreiro, trilha=trilha)
    excluir_missao(sessao, operador=mestre, missao=missao)
    sessao.commit()

    resposta = cliente.post(
        f"/v1/eu/missoes/{missao.id}/producao",
        data={"atividade_id": str(atividade.id), "texto": "Fiz."},
        headers=_cabecalhos(criar_chave, criar_sessao_de_teste, guerreiro),
    )
    assert resposta.status_code == 422


def test_o_pratico_pendente_segue_julgavel_e_credita(
    sessao, criar_persona, criar_trilha, criar_missao
):
    mestre = criar_persona(Papel.mestre)
    guerreiro = criar_persona(Papel.guerreiro)
    trilha = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    missao = criar_missao(trilha, mestre)
    _declarar_pratico(sessao, mestre, missao)
    inscrever_na_trilha(sessao, guerreiro=guerreiro, trilha=trilha)
    sessao.commit()
    submeter_desafio_de_desbloqueio(
        sessao, guerreiro=guerreiro, missao=missao, comprovacao="Montei o robô."
    )
    sessao.commit()

    excluir_missao(sessao, operador=mestre, missao=missao)
    sessao.commit()

    pendentes = listar_desbloqueios_praticos_pendentes(sessao, operador=mestre)
    assert [pendente.missao_id for pendente in pendentes] == [missao.id]
    aula_na_comunidade_do_guerreiro(sessao, guerreiro, mestre)
    julgar_desafio_pratico(
        sessao,
        operador=mestre,
        desbloqueio=pendentes[0],
        cumpriu=True,
        publicavel=True,
        desfecho="realizada",
    )
    sessao.commit()
    assert (
        sessao.query(PontoRegular).filter_by(guerreiro_id=guerreiro.id, trilha_id=trilha.id).count()
        == 1
    )


# --- Coleta da missão excluída (`RN-09-58`, decisão de 2026-12-10) ---------

INICIO_DO_VINCULO = datetime(2025, 1, 1, tzinfo=UTC)
MOMENTO_DA_MEDICAO = datetime(2026, 8, 12, 14, 0, tzinfo=UTC)


def _local_na_rua(criar_local, comunidade):
    pai = None
    for nivel in ORDEM_DOS_NIVEIS[: ORDEM_DOS_NIVEIS.index(NivelDoLocal.rua) + 1]:
        pai = criar_local(comunidade, nivel=nivel, rotulo=f"{nivel.value} de teste", local_pai=pai)
    return pai


@pytest.fixture
def coleta_aberta(
    sessao,
    criar_persona,
    criar_trilha,
    criar_missao,
    criar_desafio_de_coleta,
    criar_local,
    criar_poder_do_territorio,
):
    comunidade = ComunidadeVirtual(
        nome="Comunidade de Teste", localizacao="Bairro", granularidade_maxima="quadra"
    )
    sessao.add(comunidade)
    sessao.commit()
    criar_poder_do_territorio(criar_persona(Papel.admin))
    mestre = criar_persona(Papel.mestre)
    trilha = criar_trilha(mestre, situacao=SituacaoDaTrilha.publicada)
    missao = criar_missao(trilha, mestre)
    desafio = criar_desafio_de_coleta(missao, mestre, granularidade_exigida=NivelDoLocal.rua)
    guerreiro = criar_persona(Papel.guerreiro, comunidade=comunidade)
    vinculo = sessao.query(VinculoJogador).filter_by(guerreiro_id=guerreiro.id).one()
    vinculo.data_inicio = INICIO_DO_VINCULO
    sessao.commit()
    local = _local_na_rua(criar_local, comunidade)
    serie = abrir_serie_de_coleta(sessao, operador=guerreiro, desafio=desafio, local_id=local.id)
    sessao.commit()
    registro = gravar_registro_de_coleta(
        sessao,
        operador=guerreiro,
        serie=serie,
        momento_do_fato=MOMENTO_DA_MEDICAO,
        origem=OrigemDoRegistro.manual.value,
        valor=25.0,
        unidade="°C",
    )
    sessao.commit()
    return {
        "mestre": mestre,
        "missao": missao,
        "desafio": desafio,
        "guerreiro": guerreiro,
        "local": local,
        "serie": serie,
        "registro": registro,
    }


def test_o_desafio_some_dos_disponiveis_e_nao_abre_serie(sessao, coleta_aberta):
    c = coleta_aberta
    excluir_missao(sessao, operador=c["mestre"], missao=c["missao"])
    sessao.commit()

    pagina = consultar_desafios_disponiveis(
        sessao, operador=c["guerreiro"], cursor=None, tamanho=50
    )
    assert str(c["desafio"].id) not in {str(item.id) for item in pagina.itens}

    with pytest.raises(ErroDeValidacao):
        abrir_serie_de_coleta(
            sessao, operador=c["guerreiro"], desafio=c["desafio"], local_id=c["local"].id
        )
    sessao.rollback()
    assert sessao.query(SerieDeColeta).filter_by(desafio_de_coleta_id=c["desafio"].id).count() == 1


@pytest.mark.parametrize("origem", [OrigemDoRegistro.manual, OrigemDoRegistro.sensor])
def test_a_serie_aberta_nao_recebe_registro_e_o_anterior_fica(sessao, coleta_aberta, origem):
    c = coleta_aberta
    excluir_missao(sessao, operador=c["mestre"], missao=c["missao"])
    sessao.commit()

    with pytest.raises(ErroDeValidacao) as excinfo:
        gravar_registro_de_coleta(
            sessao,
            operador=c["guerreiro"],
            serie=c["serie"],
            momento_do_fato=MOMENTO_DA_MEDICAO,
            origem=origem.value,
            valor=26.0,
            unidade="°C",
        )
    assert excinfo.value.campo == "missao_id"
    sessao.rollback()
    registros = sessao.query(RegistroDeColeta).filter_by(serie_de_coleta_id=c["serie"].id).all()
    assert [registro.id for registro in registros] == [c["registro"].id]
