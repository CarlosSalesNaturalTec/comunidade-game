"""o prático como atividade da missão

Change `pratico-como-atividade-da-missao` (fatia 43 do PRD-09): a `missao` aponta
a atividade marcada como prático (`RF-09-155`), e o `desbloqueio_da_missao` guarda
a equipe e a aula da declaração em equipe (`RF-09-156`). Só esquema: o prático
antigo migra à mão (`RN-09-69`).

Revision ID: e2f4a6b8c0d1
Revises: d1e3f5a7b9c2
Create Date: 2026-12-14 00:00:00

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

revision: str = "e2f4a6b8c0d1"
down_revision: str | Sequence[str] | None = "d1e3f5a7b9c2"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("missao", sa.Column("atividade_do_pratico_id", sa.Uuid(), nullable=True))
    op.create_foreign_key(
        "fk_missao_atividade_do_pratico_id",
        "missao",
        "atividade",
        ["atividade_do_pratico_id"],
        ["id"],
    )
    op.add_column("desbloqueio_da_missao", sa.Column("equipe_id", sa.Uuid(), nullable=True))
    op.add_column("desbloqueio_da_missao", sa.Column("aula_id", sa.Uuid(), nullable=True))
    op.create_foreign_key(
        "desbloqueio_da_missao_equipe_id_fkey",
        "desbloqueio_da_missao",
        "equipe",
        ["equipe_id"],
        ["id"],
    )
    op.create_foreign_key(
        "desbloqueio_da_missao_aula_id_fkey",
        "desbloqueio_da_missao",
        "aula",
        ["aula_id"],
        ["id"],
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint(
        "desbloqueio_da_missao_aula_id_fkey", "desbloqueio_da_missao", type_="foreignkey"
    )
    op.drop_constraint(
        "desbloqueio_da_missao_equipe_id_fkey", "desbloqueio_da_missao", type_="foreignkey"
    )
    op.drop_column("desbloqueio_da_missao", "aula_id")
    op.drop_column("desbloqueio_da_missao", "equipe_id")
    op.drop_constraint("fk_missao_atividade_do_pratico_id", "missao", type_="foreignkey")
    op.drop_column("missao", "atividade_do_pratico_id")
