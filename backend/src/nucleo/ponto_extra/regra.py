import uuid
from datetime import datetime

from sqlalchemy import text
from sqlalchemy.orm import Session

from ..erros import ErroDeValidacao
from ..historico_de_pontuacao.lancamento import lancar_movimento_extra
from ..historico_de_pontuacao.modelo import OrigemDoLancamento
from ..resultados.modelo import DesfechoDoResultado, Resultado
from .modelo import MARCADOR_DO_ESTORNO_DA_PRESENCA, PontoExtra

# Documento 11 §5: os dois desfechos de fonte dupla creditam o mesmo
# adicional no regular e no extra.
ADICIONAL_DE_MERITO = 5
ADICIONAL_DE_MERITO_EXTRA_POR_AUXILIO = 10
# Documento 11 §5: a presença registrada em aula presencial rende 5 extras.
PONTOS_EXTRAS_DA_PRESENCA = 5


def creditar_ponto_extra(
    sessao: Session,
    *,
    guerreiro_id: uuid.UUID,
    valor: int,
    origem: OrigemDoLancamento,
    referencia_id: uuid.UUID | None,
    detalhe: str | None = None,
    momento_do_fato: datetime | None = None,
) -> PontoExtra:
    """Credita `valor` no acumulado e no saldo disponível na mesma operação
    — as duas contas só recebem crédito nesta fatia (`RF-01-56`,
    `RN-01-39`, `RN-01-40`)."""
    if valor <= 0:
        raise ErroDeValidacao(
            mensagem="Crédito de ponto extra exige valor positivo.", campo="valor"
        )

    conta = sessao.query(PontoExtra).filter_by(guerreiro_id=guerreiro_id).first()
    if conta is None:
        conta = PontoExtra(guerreiro_id=guerreiro_id, acumulado=valor, saldo_disponivel=valor)
        sessao.add(conta)
    else:
        conta.acumulado += valor
        conta.saldo_disponivel += valor
    sessao.flush()
    lancar_movimento_extra(
        sessao,
        guerreiro_id=guerreiro_id,
        valor=valor,
        valor_no_acumulado=valor,
        origem=origem,
        referencia_id=referencia_id,
        detalhe=detalhe,
        momento_do_fato=momento_do_fato,
    )
    return conta


def debitar_ponto_extra(
    sessao: Session,
    *,
    guerreiro_id: uuid.UUID,
    valor: int,
    origem: OrigemDoLancamento,
    referencia_id: uuid.UUID | None,
    detalhe: str | None = None,
    momento_do_fato: datetime | None = None,
) -> PontoExtra:
    """Debita `valor` do saldo disponível, sem tocar o acumulado — o único
    débito previsto no Ciclo 01, pela troca por recompensa avulsa
    (`RF-01-56`, `RN-01-39`, `RN-01-40`). Recusado, com o motivo nomeado,
    quando deixaria o saldo negativo — antes de a `CheckConstraint` do
    modelo recusar sem dizer por quê."""
    if valor <= 0:
        raise ErroDeValidacao(mensagem="Débito de ponto extra exige valor positivo.", campo="valor")

    conta = sessao.query(PontoExtra).filter_by(guerreiro_id=guerreiro_id).first()
    if conta is None or conta.saldo_disponivel < valor:
        raise ErroDeValidacao(
            mensagem="Saldo disponível de pontos extras insuficiente.", campo="valor"
        )

    conta.saldo_disponivel -= valor
    sessao.flush()
    lancar_movimento_extra(
        sessao,
        guerreiro_id=guerreiro_id,
        valor=-valor,
        valor_no_acumulado=0,
        origem=origem,
        referencia_id=referencia_id,
        detalhe=detalhe,
        momento_do_fato=momento_do_fato,
    )
    return conta


def estornar_ponto_extra_da_presenca(
    sessao: Session,
    *,
    guerreiro_id: uuid.UUID,
    valor: int,
    referencia_id: uuid.UUID | None,
    detalhe: str | None = None,
    momento_do_fato: datetime | None = None,
) -> PontoExtra | None:
    """Estorna o que a presença anulada creditou: tira `valor` do acumulado
    e até `valor` do saldo disponível, que para em zero quando já foi
    trocado — a anulação nunca é recusada por falta de saldo (`RF-01-83`,
    `RN-01-64`). É a única redução do acumulado: o marcador local à
    transação abre a porta do gatilho, e o do ORM, só para esta escrita
    (design — decisões 3 e 4). `valor` zero — presença anterior à regra —
    não toca a conta (`RN-01-65`)."""
    if valor <= 0:
        return None
    conta = sessao.query(PontoExtra).filter_by(guerreiro_id=guerreiro_id).first()
    if conta is None:
        return None

    acumulado_anterior, saldo_anterior = conta.acumulado, conta.saldo_disponivel
    conta.acumulado = max(conta.acumulado - valor, 0)
    conta.saldo_disponivel = max(conta.saldo_disponivel - valor, 0)

    conexao = sessao.connection()
    conexao.execute(text(f"SET LOCAL {MARCADOR_DO_ESTORNO_DA_PRESENCA} = 'on'"))
    conexao.info[MARCADOR_DO_ESTORNO_DA_PRESENCA] = True
    try:
        sessao.flush()
    finally:
        conexao.info.pop(MARCADOR_DO_ESTORNO_DA_PRESENCA, None)
        conexao.execute(text(f"SET LOCAL {MARCADOR_DO_ESTORNO_DA_PRESENCA} = 'off'"))
    lancar_movimento_extra(
        sessao,
        guerreiro_id=guerreiro_id,
        valor=conta.saldo_disponivel - saldo_anterior,
        valor_no_acumulado=conta.acumulado - acumulado_anterior,
        origem=OrigemDoLancamento.estorno_de_presenca,
        referencia_id=referencia_id,
        detalhe=detalhe,
        momento_do_fato=momento_do_fato,
    )
    return conta


def creditar_ponto_extra_do_resultado(
    sessao: Session, *, resultado: Resultado, detalhe: str | None = None
) -> None:
    """Fonte dupla do documento 11 §5: só `realizada_com_merito` e
    `merito_extra_por_auxilio` creditam ponto extra, junto do regular
    (`RF-01-56`)."""
    if resultado.desfecho == DesfechoDoResultado.realizada_com_merito:
        valor = ADICIONAL_DE_MERITO
    elif resultado.desfecho == DesfechoDoResultado.merito_extra_por_auxilio:
        valor = ADICIONAL_DE_MERITO_EXTRA_POR_AUXILIO
    else:
        return
    creditar_ponto_extra(
        sessao,
        guerreiro_id=resultado.guerreiro_id,
        valor=valor,
        origem=OrigemDoLancamento.merito_do_resultado,
        referencia_id=resultado.id,
        detalhe=detalhe,
        momento_do_fato=resultado.momento_do_fato,
    )
