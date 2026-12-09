"""agrega portada a libros

Revision ID: 0003
Revises: 0002
Create Date: 2026-12-08
"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "0003"
down_revision: Union[str, Sequence[str], None] = "0002"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Nullable: los libros que ya existían se quedan sin portada y el front les dibuja una.
    op.add_column("libros", sa.Column("portada", sa.String(length=300), nullable=True))


def downgrade() -> None:
    op.drop_column("libros", "portada")
