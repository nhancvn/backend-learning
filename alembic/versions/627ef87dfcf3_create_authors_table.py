"""create authors table

Revision ID: 627ef87dfcf3
Revises:
Create Date: 2026-08-12 14:23:07.992431

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "627ef87dfcf3"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "authors",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_authors_id",
        "authors",
        ["id"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index("ix_authors_id", table_name="authors")
    op.drop_table("authors")