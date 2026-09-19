"""Remove description from songs

Revision ID: c4b1d9a7e632
Revises: a0bf5b2f93f9
Create Date: 2026-09-19

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
import sqlmodel


revision: str = "c4b1d9a7e632"
down_revision: Union[str, Sequence[str], None] = "a0bf5b2f93f9"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_column("songs", "description")


def downgrade() -> None:
    op.add_column(
        "songs",
        sa.Column(
            "description",
            sqlmodel.sql.sqltypes.AutoString(length=255),
            nullable=True,
        ),
    )
