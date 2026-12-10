"""carimbo da missão excluída e unicidades só entre as vigentes

Change `missao-excluida-e-carimbada` (fatia 29 do PRD-09): a `missao` ganha
`removida_em` (`RN-09-58`); a unicidade de posição passa a restrição de exclusão
parcial adiável — índice parcial não é adiável, e o movimento e a exclusão
dependem do adiamento — e o índice da sondagem passa a valer só entre as
vigentes (design — decisão 2).

Revision ID: d1e3f5a7b9c2
Revises: c3d5e7f9a1b2
Create Date: 2026-12-10 00:00:00

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

revision: str = "d1e3f5a7b9c2"
down_revision: str | Sequence[str] | None = "c3d5e7f9a1b2"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        "missao",
        sa.Column("removida_em", sa.DateTime(timezone=True), nullable=True),
    )
    op.drop_constraint("uq_missao_trilha_id_posicao", "missao", type_="unique")
    op.execute(
        "ALTER TABLE missao ADD CONSTRAINT ex_missao_vigente_trilha_id_posicao "
        "EXCLUDE USING btree (trilha_id WITH =, posicao WITH =) "
        "WHERE (removida_em IS NULL) DEFERRABLE INITIALLY IMMEDIATE"
    )
    op.drop_index("uq_missao_sondagem_por_trilha", table_name="missao")
    op.create_index(
        "uq_missao_sondagem_por_trilha",
        "missao",
        ["trilha_id"],
        unique=True,
        postgresql_where=sa.text("e_sondagem AND removida_em IS NULL"),
    )


def downgrade() -> None:
    """Downgrade schema."""
    # Apagar a carimbada viola as chaves de treze tabelas, e mantê-la quebra a
    # unicidade antiga: com carimbada no banco, o `downgrade` recusa rodar
    # (design — Migration Plan).
    carimbadas = (
        op.get_bind()
        .execute(sa.text("SELECT count(*) FROM missao WHERE removida_em IS NOT NULL"))
        .scalar()
    )
    if carimbadas:
        raise RuntimeError(f"Há {carimbadas} missão(ões) carimbada(s); o downgrade não as desfaz.")
    op.drop_index("uq_missao_sondagem_por_trilha", table_name="missao")
    op.create_index(
        "uq_missao_sondagem_por_trilha",
        "missao",
        ["trilha_id"],
        unique=True,
        postgresql_where=sa.text("e_sondagem"),
    )
    op.execute("ALTER TABLE missao DROP CONSTRAINT ex_missao_vigente_trilha_id_posicao")
    op.create_unique_constraint(
        "uq_missao_trilha_id_posicao",
        "missao",
        ["trilha_id", "posicao"],
        deferrable=True,
        initially="IMMEDIATE",
    )
    op.drop_column("missao", "removida_em")
