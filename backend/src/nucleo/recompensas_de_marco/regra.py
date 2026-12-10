import uuid
from dataclasses import dataclass
from decimal import Decimal

from sqlalchemy.orm import Session

from ..aulas.modelo import Aula, Presenca
from ..aulas.regra import aula_de_referencia_da_comunidade, presenca_vigente
from ..comunidades.modelo import VinculoJogador
from ..comunidades.regra import comunidades_do_mestre, filtrar_personas_por_comunidades
from ..erros import ErroDeValidacao, PermissaoNegada
from ..livro_razao.regra import lancar_debito
from ..personas.modelo import Nick, Papel, Persona
from ..pontos_de_apoio.modelo import PontoDeApoio
from ..recursos.modelo import FinalidadeDoRecurso, NaturezaDoRecurso, TipoDeRecurso
from ..recursos.regra import (
    consultar_valor_de_referencia,
    exigir_finalidade,
    exigir_tipo_de_recurso_ativo,
)
from ..reservas.regra import disponivel_de
from ..tempo import agora
from ..trilhas.modelo import Missao, Trilha
from ..trilhas.regra import conferir_posse_da_trilha, missoes_desbloqueadas_pelo_guerreiro
from .modelo import CienciaDaRecompensa, EntregaDeRecompensa, RecompensaDeMarco


def declarar_recompensa_de_marco(
    sessao: Session,
    *,
    operador: Persona,
    trilha: Trilha | None,
    missao: Missao | None,
    tipo: TipoDeRecurso | None,
    quantidade: Decimal | None,
) -> RecompensaDeMarco:
    """Só o Mestre autor da trilha declara, pela mesma conferência de posse
    do restante dela (`RF-09-71`, design — Decisions). O marco precisa ser
    uma missão **desta** trilha: as demais espécies do documento 02 §8.1
    ainda não são verificáveis pelo núcleo (`RN-09-26`, `RN-09-39`). A
    declaração não recebe preço nem contrapartida — não há campo para isso
    aqui; quem tenta declará-los é recusado pela própria rota."""
    if trilha is None:
        raise ErroDeValidacao(mensagem="Recompensa de marco exige uma trilha.", campo="trilha_id")
    conferir_posse_da_trilha(trilha, operador)

    if missao is None or missao.trilha_id != trilha.id:
        raise ErroDeValidacao(
            mensagem="O marco precisa ser uma missão desta trilha; só a missão é aceita "
            "como marco.",
            campo="missao_id",
        )
    if tipo is None:
        raise ErroDeValidacao(
            mensagem="Recompensa de marco exige um tipo de recurso existente.",
            campo="tipo_de_recurso_id",
        )
    exigir_tipo_de_recurso_ativo(tipo)
    exigir_finalidade(tipo, FinalidadeDoRecurso.recompensa)
    if quantidade is None or quantidade <= 0:
        raise ErroDeValidacao(
            mensagem="Recompensa de marco exige quantidade positiva.", campo="quantidade"
        )

    recompensa = RecompensaDeMarco(
        trilha_id=trilha.id,
        missao_id=missao.id,
        tipo_de_recurso_id=tipo.id,
        quantidade=quantidade,
        autor_id=operador.id,
        papel_do_autor=operador.papel.value,
    )
    sessao.add(recompensa)
    sessao.flush()
    return recompensa


def listar_recompensas_de_marco(sessao: Session, *, trilha_id) -> list[RecompensaDeMarco]:
    """As recompensas de marco declaradas numa trilha, para a gestão
    (`RF-09-71`)."""
    return (
        sessao.query(RecompensaDeMarco)
        .filter_by(trilha_id=trilha_id)
        .order_by(RecompensaDeMarco.registrado_em.desc())
        .all()
    )


def _bloquear_recompensa(sessao: Session, *, recompensa: RecompensaDeMarco) -> None:
    """`SELECT ... FOR UPDATE` da linha da recompensa, para que duas
    entregas concorrentes da última vaga não passem as duas pela
    verificação de quantidade (mesmo padrão de
    `catalogo_avulso.regra._bloquear_item`)."""
    sessao.query(RecompensaDeMarco.id).filter_by(id=recompensa.id).with_for_update().all()
    sessao.refresh(recompensa)


def _conferir_marco_alcancado(
    sessao: Session,
    *,
    recompensa: RecompensaDeMarco,
    guerreiro: Persona,
    campo: str = "guerreiro_id",
) -> None:
    """A conferência de **marco alcançado**, que é o desbloqueio da missão
    pelo Guerreiro(a) — e, no desafio prático, só depois do julgamento do
    Mestre autor, porque antes dele a missão não consta das desbloqueadas.

    É **uma só** para a recusa da entrega e para a recusa da ciência: o
    desenho não duplica a derivação do percurso, e a mesma regra que impede
    entregar o que não foi conquistado impede avisar o que não foi
    conquistado (`RF-05-14`, `RF-09-84`, `RN-05-50`, design — decisão 2)."""
    desbloqueadas = missoes_desbloqueadas_pelo_guerreiro(
        sessao, guerreiro_id=guerreiro.id, trilha_id=recompensa.trilha_id
    )
    if recompensa.missao_id not in desbloqueadas:
        raise ErroDeValidacao(
            mensagem="Este Guerreiro(a) ainda não alcançou o marco declarado.",
            campo=campo,
        )


def _valorar_debito(sessao: Session, *, tipo: TipoDeRecurso, quantidade: Decimal) -> Decimal:
    """A baixa da entrega é valorada pela vigência do valor de referência no
    dia da entrega, no mesmo mecanismo de `trocas.regra._valorar_debito`
    (design — Decisions)."""
    referencia = consultar_valor_de_referencia(sessao, tipo=tipo, data=agora().date())
    if referencia is None:
        raise ErroDeValidacao(
            mensagem="Nenhuma vigência do valor de referência cobre a data da entrega.",
            campo="ponto_de_apoio_id",
        )
    return (quantidade * referencia.valor_em_moedas).quantize(Decimal("0.01"))


def _validar_entrega(
    sessao: Session,
    *,
    recompensa: RecompensaDeMarco,
    tipo: TipoDeRecurso,
    operador: Persona,
    guerreiro: Persona,
    ponto_de_apoio: PontoDeApoio,
) -> None:
    """As cinco recusas, nesta ordem — durável, lastro, já recebeu, comunidade,
    marco alcançado —, todas antes de qualquer escrita (`RF-07-13`,
    `RF-09-76`, `RN-07-07`, `RN-09-26`, invariante 9).

    A quantidade declarada é o que **cada** Guerreiro(a) recebe, não teto da
    turma: entregas a outros nunca recusam esta, e quem limita quantos
    recebem é o lastro. A recusa é da segunda entrega ao **mesmo**
    Guerreiro(a), feita sob a trava de `_bloquear_recompensa` (decisão do
    fundador de 2026-11-09, documento 02 §8.1)."""
    if tipo.natureza == NaturezaDoRecurso.duravel:
        raise ErroDeValidacao(
            mensagem="Recurso de natureza durável é patrimônio e nunca lastreia recompensa.",
            campo="recompensa_de_marco_id",
        )

    # O disponível, não o saldo: o reservado para aula ou desafio extra não
    # lastreia a entrega (`RF-07-13`, `RN-07-01`, `RN-07-42`).
    saldo_disponivel = disponivel_de(
        sessao, tipo_de_recurso_id=tipo.id, ponto_de_apoio_id=ponto_de_apoio.id
    )
    if saldo_disponivel < recompensa.quantidade:
        raise ErroDeValidacao(
            mensagem="Lastro insuficiente no ponto de apoio informado para esta entrega.",
            campo="ponto_de_apoio_id",
        )

    ja_recebeu = (
        sessao.query(EntregaDeRecompensa.id)
        .filter_by(recompensa_de_marco_id=recompensa.id, guerreiro_id=guerreiro.id)
        .first()
    )
    if ja_recebeu is not None:
        raise ErroDeValidacao(
            mensagem="Este Guerreiro(a) já recebeu esta recompensa.",
            campo="guerreiro_id",
        )

    vinculo_guerreiro: VinculoJogador | None = guerreiro.vinculo_vigente
    if (
        vinculo_guerreiro is None
        or vinculo_guerreiro.comunidade_virtual_id
        not in comunidades_do_mestre(sessao, mestre=operador)
    ):
        raise ErroDeValidacao(
            mensagem="Só o Mestre vinculado à comunidade do Guerreiro(a) confirma a entrega.",
            campo="guerreiro_id",
        )

    _conferir_marco_alcancado(sessao, recompensa=recompensa, guerreiro=guerreiro)


def registrar_entrega(
    sessao: Session,
    *,
    operador: Persona,
    recompensa: RecompensaDeMarco | None,
    guerreiro: Persona | None,
    aula: Aula | None = None,
) -> EntregaDeRecompensa:
    """Restrita ao Mestre — o Admin nunca confirma a entrega (`RF-02-50`,
    `RF-02-51`, `RN-02-17`). Grava a entrega e emite o débito numa operação
    só, sem tocar ponto regular nem extra do Guerreiro(a) (`RF-07-13`,
    `RN-07-08`, `RN-07-36`, `RN-07-15`).

    O ponto de apoio vem da `aula` declarada (App 01, no encontro) ou, sem
    ela, da **aula imediatamente anterior** da comunidade do Guerreiro(a) —
    o Mestre nunca o escolhe (`RF-09-76`, change
    `entrega-pelo-disponivel-e-pela-aprovacao`, design — decisão 3).
    Declarada a aula, o recurso sai do ponto de apoio dela — que ela
    declara obrigatoriamente (`RF-01-71`) —, o lastro é reverificado contra o
    saldo desse ponto pela mesma conferência de sempre, e a entrega exige
    presença registrada e não anulada do Guerreiro(a) naquela aula: no
    encontro entrega-se a quem chegou (`RF-09-76`, documento 02 §8.1,
    decisão do fundador de 2026-10-30, design — decisão 2)."""
    if operador.papel != Papel.mestre:
        raise PermissaoNegada(mensagem="Só o Mestre confirma a entrega da recompensa de marco.")
    if recompensa is None:
        raise ErroDeValidacao(
            mensagem="Entrega exige uma recompensa de marco existente.",
            campo="recompensa_de_marco_id",
        )
    if guerreiro is None:
        raise ErroDeValidacao(mensagem="Entrega exige o Guerreiro(a).", campo="guerreiro_id")
    if aula is None:
        vinculo = guerreiro.vinculo_vigente
        aula = (
            aula_de_referencia_da_comunidade(sessao, comunidade_id=vinculo.comunidade_virtual_id)
            if vinculo is not None
            else None
        )
        if aula is None:
            raise ErroDeValidacao(
                mensagem="A comunidade deste Guerreiro(a) ainda não teve aula: não há ponto de "
                "apoio de onde a recompensa saia.",
                campo="aula_id",
            )
    elif presenca_vigente(sessao, aula_id=aula.id, guerreiro_id=guerreiro.id) is None:
        raise ErroDeValidacao(
            mensagem="No encontro a entrega é de quem chegou: este Guerreiro(a) não tem "
            "presença registrada nesta aula.",
            campo="guerreiro_id",
        )
    ponto_de_apoio = sessao.get(PontoDeApoio, aula.ponto_de_apoio_id)

    tipo = sessao.get(TipoDeRecurso, recompensa.tipo_de_recurso_id)

    _bloquear_recompensa(sessao, recompensa=recompensa)
    _validar_entrega(
        sessao,
        recompensa=recompensa,
        tipo=tipo,
        operador=operador,
        guerreiro=guerreiro,
        ponto_de_apoio=ponto_de_apoio,
    )

    valor_em_moedas = _valorar_debito(sessao, tipo=tipo, quantidade=recompensa.quantidade)
    lancamento = lancar_debito(
        sessao,
        tipo_de_recurso_id=tipo.id,
        ponto_de_apoio_id=ponto_de_apoio.id,
        quantidade=recompensa.quantidade,
        valor_em_moedas=valor_em_moedas,
        operador=operador,
        aula_id=None,
    )

    entrega = EntregaDeRecompensa(
        recompensa_de_marco_id=recompensa.id,
        guerreiro_id=guerreiro.id,
        ponto_de_apoio_id=ponto_de_apoio.id,
        lancamento_id=lancamento.id,
        autor_id=operador.id,
        papel_do_autor=operador.papel.value,
    )
    sessao.add(entrega)
    sessao.flush()
    return entrega


@dataclass
class RecompensaConquistada:
    """Uma recompensa cujo marco o Guerreiro(a) alcançou, com o que a tela
    precisa dizer a ele: o **nome** e a **unidade** do tipo de recurso, sem
    os quais a criança não distingue o livro da camisa nem do kit, a
    situação da entrega e se ele já teve **ciência** do aviso (`RF-05-45`,
    `RN-05-50`).

    NEVER traz valor em moedas nem em reais: o custo fica no lançamento,
    invisível para a criança (invariante 16)."""

    recompensa: RecompensaDeMarco
    tipo_de_recurso_nome: str
    tipo_de_recurso_unidade: str
    entrega: EntregaDeRecompensa | None
    ciente: bool


def listar_recompensas_conquistadas(
    sessao: Session, *, guerreiro: Persona
) -> list[RecompensaConquistada]:
    """As recompensas cujo marco o Guerreiro(a) já alcançou, entregues ou
    não — reaproveita `missoes_desbloqueadas_pelo_guerreiro`, a mesma
    derivação que `_conferir_marco_alcancado` já usa para recusar a entrega
    e a ciência do marco não alcançado, sem duplicar a consulta de percurso
    (`RF-05-45`, design — Decisions 6). Agrupa as recompensas por trilha
    para chamar a derivação uma vez por trilha, não uma vez por recompensa."""
    recompensas_por_trilha: dict[uuid.UUID, list[RecompensaDeMarco]] = {}
    for recompensa in sessao.query(RecompensaDeMarco).all():
        recompensas_por_trilha.setdefault(recompensa.trilha_id, []).append(recompensa)

    entregas_por_recompensa = {
        entrega.recompensa_de_marco_id: entrega
        for entrega in (
            sessao.query(EntregaDeRecompensa).filter_by(guerreiro_id=guerreiro.id).all()
        )
    }
    # A ciência é do par, então a do Guerreiro(a) em sessão é o que basta.
    ciencias = {
        ciencia.recompensa_de_marco_id
        for ciencia in (
            sessao.query(CienciaDaRecompensa).filter_by(guerreiro_id=guerreiro.id).all()
        )
    }
    tipos = {tipo.id: tipo for tipo in sessao.query(TipoDeRecurso).all()}

    conquistadas: list[RecompensaConquistada] = []
    for trilha_id, recompensas_da_trilha in recompensas_por_trilha.items():
        desbloqueadas = missoes_desbloqueadas_pelo_guerreiro(
            sessao, guerreiro_id=guerreiro.id, trilha_id=trilha_id
        )
        for recompensa in recompensas_da_trilha:
            if recompensa.missao_id not in desbloqueadas:
                continue
            tipo = tipos.get(recompensa.tipo_de_recurso_id)
            conquistadas.append(
                RecompensaConquistada(
                    recompensa=recompensa,
                    tipo_de_recurso_nome=tipo.nome if tipo is not None else "",
                    tipo_de_recurso_unidade=tipo.unidade if tipo is not None else "",
                    entrega=entregas_por_recompensa.get(recompensa.id),
                    ciente=recompensa.id in ciencias,
                )
            )
    return conquistadas


def dar_ciencia_da_recompensa(
    sessao: Session,
    *,
    operador: Persona,
    recompensa: RecompensaDeMarco | None,
) -> CienciaDaRecompensa:
    """A ciência é **do próprio Guerreiro(a)**: ninguém a dá por ele, e por
    isso não há parâmetro de Guerreiro no corpo — é o operador em sessão
    (`RF-05-45`, `RN-05-50`).

    Marco não alcançado é recusado pela **mesma** conferência que recusa a
    entrega, que é também o que faz o desafio prático esperar o julgamento do
    Mestre autor. Dar ciência de novo **mantém** a que havia e devolve sem
    erro: o avançar da tela pode chegar duas vezes numa rede ruim, e isso não
    é erro a tratar (design — decisão 8)."""
    if operador.papel != Papel.guerreiro:
        raise PermissaoNegada(
            mensagem="Só o Guerreiro(a) dá ciência das próprias recompensas conquistadas."
        )
    if recompensa is None:
        raise ErroDeValidacao(
            mensagem="Ciência exige uma recompensa de marco existente.",
            campo="recompensa_de_marco_id",
        )

    _conferir_marco_alcancado(
        sessao, recompensa=recompensa, guerreiro=operador, campo="recompensa_de_marco_id"
    )

    ja_tem = (
        sessao.query(CienciaDaRecompensa)
        .filter_by(recompensa_de_marco_id=recompensa.id, guerreiro_id=operador.id)
        .first()
    )
    if ja_tem is not None:
        return ja_tem

    ciencia = CienciaDaRecompensa(
        recompensa_de_marco_id=recompensa.id,
        guerreiro_id=operador.id,
        autor_id=operador.id,
        papel_do_autor=operador.papel.value,
    )
    sessao.add(ciencia)
    sessao.flush()
    return ciencia


def listar_entregas(sessao: Session, *, operador: Persona) -> list[EntregaDeRecompensa]:
    """Guerreiro(a) lê só as próprias; o Mestre, as das comunidades a que
    está vinculado; o **Admin lê todas**, sem filtro de comunidade — sem
    moedas nem reais na saída, o custo real fica no livro-razão
    (`RF-07-13`, `RN-07-05`).

    O ramo do Admin é decisão do fundador de 2026-10-30: a redação anterior
    o mandava ler "a comunidade a que está vinculado", e o Admin nunca teve
    vínculo de comunidade — a leitura dele saía **sempre vazia** em
    produção, e a tela de entregas confirmadas do Acervo com ela. Aplica o
    precedente de `trocas.listar_trocas`, que é a leitura irmã: Admin sem
    recorte.
    """
    if operador.papel == Papel.guerreiro:
        return (
            sessao.query(EntregaDeRecompensa)
            .filter_by(guerreiro_id=operador.id)
            .order_by(EntregaDeRecompensa.registrado_em.desc())
            .all()
        )
    if operador.papel == Papel.admin:
        return (
            sessao.query(EntregaDeRecompensa)
            .order_by(EntregaDeRecompensa.registrado_em.desc())
            .all()
        )
    if operador.papel == Papel.mestre:
        alvos = comunidades_do_mestre(sessao, mestre=operador)
        if not alvos:
            return []
        return (
            sessao.query(EntregaDeRecompensa)
            .join(
                VinculoJogador,
                (VinculoJogador.guerreiro_id == EntregaDeRecompensa.guerreiro_id)
                & (VinculoJogador.data_fim.is_(None)),
            )
            .filter(VinculoJogador.comunidade_virtual_id.in_(alvos))
            .order_by(EntregaDeRecompensa.registrado_em.desc())
            .all()
        )
    raise PermissaoNegada(mensagem="Persona sem histórico de entregas a consultar.")


@dataclass(frozen=True)
class PendenciaDeEntrega:
    """Um par Guerreiro(a)/recompensa que o Mestre da comunidade precisa
    entregar (`RF-09-75`, design — decisão 7). A quantidade é o que cada
    Guerreiro(a) recebe, então a entrega a um nunca marca a pendência dos
    outros; o lastro segue reverificado no ato pela mesma `_validar_entrega`
    (decisão do fundador de 2026-11-09)."""

    guerreiro_id: uuid.UUID
    guerreiro_nick: str
    guerreiro_avatar: str
    trilha_id: uuid.UUID
    trilha_nome: str
    missao_id: uuid.UUID
    missao_titulo: str
    recompensa_de_marco_id: uuid.UUID
    tipo_de_recurso_id: uuid.UUID
    # O **nome** e a **unidade** do tipo, pelo mesmo motivo de
    # `RecompensaConquistada`: sem eles a tela só tem "1" a dizer, sem
    # distinguir o livro da camisa nem do kit. O valor em moedas segue fora
    # (invariante 16).
    tipo_de_recurso_nome: str
    tipo_de_recurso_unidade: str
    quantidade: Decimal


def _guerreiros_com_presenca_na_aula(sessao: Session, *, aula: Aula) -> list[Persona]:
    """Quem tem presença **registrada e não anulada** naquela aula — o
    recorte do encontro: quem o Mestre tem à frente é quem chegou
    (`RF-09-75`, decisão do fundador de 2026-10-30)."""
    return (
        sessao.query(Persona)
        .join(Presenca, Presenca.guerreiro_id == Persona.id)
        .filter(
            Persona.papel == Papel.guerreiro,
            Presenca.aula_id == aula.id,
            Presenca.anulada_em.is_(None),
        )
        .all()
    )


def listar_entregas_pendentes(
    sessao: Session, *, operador: Persona, aula_id: uuid.UUID | None = None
) -> list[PendenciaDeEntrega]:
    """A fila do Mestre em sessão — todo Guerreiro(a) da **comunidade** dele
    (vínculo vigente, não a autoria da trilha) que desbloqueou um marco com
    recompensa declarada e ainda não a recebeu (`RF-09-75`, `RN-09-18`,
    design — decisão 7). Persona que não é Mestre é recusada com 403; Mestre
    sem vínculo vigente recebe fila vazia, nunca erro.

    Com `aula_id`, a fila é a do **encontro**: alcança só quem tem presença
    registrada e não anulada naquela aula, e não a comunidade inteira. A aula
    precisa ser de uma comunidade do Mestre — a de outra é recusada com 403,
    e não com fila vazia, porque aí o pedido é que está errado (`RF-09-75`,
    design — decisão 1)."""
    if operador.papel != Papel.mestre:
        raise PermissaoNegada(mensagem="Só o Mestre lê a fila de entregas pendentes.")

    alvos = comunidades_do_mestre(sessao, mestre=operador)

    if aula_id is not None:
        aula = sessao.get(Aula, aula_id)
        if aula is None or aula.comunidade_virtual_id not in alvos:
            raise PermissaoNegada(
                mensagem="Só o Mestre vinculado à comunidade da aula lê a fila do encontro."
            )
        guerreiros_da_comunidade = _guerreiros_com_presenca_na_aula(sessao, aula=aula)
    else:
        if not alvos:
            return []
        consulta = sessao.query(Persona).filter(Persona.papel == Papel.guerreiro)
        guerreiros_da_comunidade = filtrar_personas_por_comunidades(consulta, alvos).all()

    pendencias: list[PendenciaDeEntrega] = []
    for recompensa in sessao.query(RecompensaDeMarco).all():
        for guerreiro in guerreiros_da_comunidade:
            desbloqueadas = missoes_desbloqueadas_pelo_guerreiro(
                sessao, guerreiro_id=guerreiro.id, trilha_id=recompensa.trilha_id
            )
            if recompensa.missao_id not in desbloqueadas:
                continue

            ja_recebeu = (
                sessao.query(EntregaDeRecompensa)
                .filter_by(recompensa_de_marco_id=recompensa.id, guerreiro_id=guerreiro.id)
                .first()
                is not None
            )
            if ja_recebeu:
                continue

            nick = sessao.query(Nick).filter_by(persona_id=guerreiro.id).first()
            trilha = sessao.get(Trilha, recompensa.trilha_id)
            # Fato gravado: a recompensa da missão carimbada segue a entregar
            # (`RN-09-60`), por isso a missão não passa pelo filtro do carimbo.
            missao = sessao.get(Missao, recompensa.missao_id)
            tipo = sessao.get(TipoDeRecurso, recompensa.tipo_de_recurso_id)
            pendencias.append(
                PendenciaDeEntrega(
                    guerreiro_id=guerreiro.id,
                    guerreiro_nick=nick.valor if nick is not None else "",
                    guerreiro_avatar=guerreiro.avatar or "",
                    trilha_id=recompensa.trilha_id,
                    trilha_nome=trilha.nome if trilha is not None else "",
                    missao_id=recompensa.missao_id,
                    missao_titulo=missao.titulo if missao is not None else "",
                    recompensa_de_marco_id=recompensa.id,
                    tipo_de_recurso_id=recompensa.tipo_de_recurso_id,
                    tipo_de_recurso_nome=tipo.nome if tipo is not None else "",
                    tipo_de_recurso_unidade=tipo.unidade if tipo is not None else "",
                    quantidade=recompensa.quantidade,
                )
            )
    return pendencias


def entregar_na_aprovacao(
    sessao: Session,
    *,
    operador: Persona,
    guerreiro: Persona,
    trilha_id: uuid.UUID,
    desbloqueadas_antes: set[uuid.UUID],
) -> list[EntregaDeRecompensa]:
    """A aprovação do desafio prático **é** a entrega: cada recompensa da
    trilha cujo marco entrou no percurso com este julgamento é entregue no
    mesmo ato, pela mesma `registrar_entrega` — mesma conferência, mesmo
    ponto de apoio da aula anterior. Cada tentativa corre num `SAVEPOINT`: a
    recusa — quem julga sem vínculo com a comunidade, sem lastro, sem aula —
    desfaz só aquela entrega, que fica na fila, e nunca o julgamento
    (`RF-09-146`, `RN-09-63`, `RN-07-44`, design — decisão 4)."""
    alcancadas = (
        missoes_desbloqueadas_pelo_guerreiro(sessao, guerreiro_id=guerreiro.id, trilha_id=trilha_id)
        - desbloqueadas_antes
    )
    if not alcancadas or operador.papel != Papel.mestre:
        return []

    recompensas = (
        sessao.query(RecompensaDeMarco)
        .filter(
            RecompensaDeMarco.trilha_id == trilha_id,
            RecompensaDeMarco.missao_id.in_(alcancadas),
        )
        .order_by(RecompensaDeMarco.registrado_em.asc())
        .all()
    )
    entregues = []
    for recompensa in recompensas:
        ponto_de_restauracao = sessao.begin_nested()
        try:
            entrega = registrar_entrega(
                sessao, operador=operador, recompensa=recompensa, guerreiro=guerreiro
            )
        except (ErroDeValidacao, PermissaoNegada):
            ponto_de_restauracao.rollback()
            continue
        ponto_de_restauracao.commit()
        entregues.append(entrega)
    return entregues
