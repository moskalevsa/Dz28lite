"""Добавление цены

Revision ID: 6f335e6b3a41
Revises: 31d7ec6b7e17
Create Date: 2025-09-30 13:18:09.260431

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '6f335e6b3a41'
down_revision: Union[str, Sequence[str], None] = '31d7ec6b7e17'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
