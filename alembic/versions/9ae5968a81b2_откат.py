"""Добавление цены

Revision ID: 9ae5968a81b2
Revises: 6f335e6b3a41
Create Date: 2025-09-30 13:38:52.771670

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9ae5968a81b2'
down_revision: Union[str, Sequence[str], None] = '6f335e6b3a41'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
