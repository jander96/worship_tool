"""add is_live property to program

Revision ID: 5f35fdc6f059
Revises: f679f3e099ad
Create Date: 2025-10-02 08:51:31.347771

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5f35fdc6f059'
down_revision: Union[str, Sequence[str], None] = 'f679f3e099ad'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('worshipprogram', sa.Column('is_live', sa.Boolean(), nullable=True))
    op.execute('UPDATE worshipprogram SET is_live = FALSE WHERE is_live IS NULL')
    op.alter_column('worshipprogram', 'is_live', nullable=False, server_default=False)

def downgrade() -> None:
    op.drop_column('worshipprogram', 'is_live')
