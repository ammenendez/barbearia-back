"""add tipo to servicos

Revision ID: 0002_add_tipo_to_servicos
Revises: 0001_create_servicos_table
Create Date: 2026-06-01 00:00:00.000000
"""

from alembic import op
import sqlalchemy as sa


revision = "0002_add_tipo_to_servicos"
down_revision = "0001_create_servicos_table"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "servicos",
        sa.Column(
            "tipo",
            sa.String(length=20),
            nullable=False,
            server_default="cabelo",
        ),
    )
    op.alter_column("servicos", "tipo", server_default=None)


def downgrade() -> None:
    op.drop_column("servicos", "tipo")
