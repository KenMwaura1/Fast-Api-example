"""Add note owner and lifecycle filter index

Revision ID: bd23f6a8c3e1
Revises: 3fcc41254e35
Create Date: 2027-01-02
"""

from typing import Sequence, Union

from alembic import op


revision: str = "bd23f6a8c3e1"
down_revision: Union[str, Sequence[str], None] = "3fcc41254e35"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_index(
        "ix_notes_owner_deleted_created",
        "notes",
        ["owner_id", "is_deleted", "created_date"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index("ix_notes_owner_deleted_created", table_name="notes")
