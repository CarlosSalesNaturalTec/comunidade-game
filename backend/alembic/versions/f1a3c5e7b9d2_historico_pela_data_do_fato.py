"""o histórico pela data do fato

Change `historico-pela-data-do-fato` (correção no PRD-01): o lançamento de
pontuação guarda a data do fato que o causou (`RF-01-88`, PRD-01 §9), e o
histórico é lido por ela (`RF-01-89`). Os lançamentos já gravados recebem a data
do fato referenciado; sem fato com data própria, a do registro.

Revision ID: f1a3c5e7b9d2
Revises: e2f4a6b8c0d1
Create Date: 2026-12-17 00:00:00

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

revision: str = "f1a3c5e7b9d2"
down_revision: str | Sequence[str] | None = "e2f4a6b8c0d1"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

# Origem do lançamento → tabela do fato com `momento_do_fato` (design — decisão 5).
_FATOS_COM_DATA = (
    ("resultado", "resultado"),
    ("merito_do_resultado", "resultado"),
    ("presenca", "presenca"),
    ("ocorrencia_de_conduta", "ocorrencia_de_conduta"),
    ("registro_de_coleta", "registro_de_coleta"),
)


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "lancamento_de_pontuacao",
        sa.Column("momento_do_fato", sa.DateTime(timezone=True), nullable=True),
    )

    # Mudança de esquema, não edição de lançamento: valor, conta e origem não
    # são tocados (`RN-01-67`). O gatilho volta antes do fim do upgrade.
    op.execute(
        "ALTER TABLE lancamento_de_pontuacao "
        "DISABLE TRIGGER trg_lancamento_de_pontuacao_somente_insercao"
    )
    op.execute("UPDATE lancamento_de_pontuacao SET momento_do_fato = registrado_em")
    for origem, tabela in _FATOS_COM_DATA:
        op.execute(
            f"""
            UPDATE lancamento_de_pontuacao AS l
            SET momento_do_fato = f.momento_do_fato
            FROM {tabela} AS f
            WHERE l.origem = '{origem}' AND f.id = l.referencia_id
            """
        )
    op.execute(
        "ALTER TABLE lancamento_de_pontuacao "
        "ENABLE TRIGGER trg_lancamento_de_pontuacao_somente_insercao"
    )

    op.alter_column(
        "lancamento_de_pontuacao",
        "momento_do_fato",
        nullable=False,
        server_default=sa.func.now(),
    )
    op.drop_index(
        "ix_lancamento_de_pontuacao_guerreiro_registrado_em",
        table_name="lancamento_de_pontuacao",
    )
    op.create_index(
        "ix_lancamento_de_pontuacao_guerreiro_momento_do_fato",
        "lancamento_de_pontuacao",
        ["guerreiro_id", "momento_do_fato", "id"],
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(
        "ix_lancamento_de_pontuacao_guerreiro_momento_do_fato",
        table_name="lancamento_de_pontuacao",
    )
    op.create_index(
        "ix_lancamento_de_pontuacao_guerreiro_registrado_em",
        "lancamento_de_pontuacao",
        ["guerreiro_id", "registrado_em", "id"],
    )
    op.drop_column("lancamento_de_pontuacao", "momento_do_fato")
