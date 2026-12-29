"""add content column to posts table

Revision ID: a87b3c210f6b
Revises: 7f5a39ffeb49
Create Date: 2026-12-28 17:05:20.346669

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a87b3c210f6b'
down_revision: Union[str, Sequence[str], None] = '7f5a39ffeb49'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() :
    op.add_column('posts', sa.Column('content', sa.String(), nullable=False))
    pass

def downgrade() :
    op.drop_column('posts', 'content')
    pass
