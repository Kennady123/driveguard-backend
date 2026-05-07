"""full_name

Revision ID: 46ab5e2c45db
Revises: e5811a22b1cd
Create Date: 2026-05-06 21:13:58.912722

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = '46ab5e2c45db'
down_revision: Union[str, Sequence[str], None] = 'e5811a22b1cd'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.alter_column('user', 'name', new_column_name='full_name',existing_type=sa.String(length=100))


def downgrade() -> None:
    """Downgrade schema."""
    op.alter_column('user', 'full_name', new_column_name='name',existing_type=sa.String(length=100))
