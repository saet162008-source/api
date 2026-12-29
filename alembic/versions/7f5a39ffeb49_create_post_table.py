"""create post table

Revision ID: 7f5a39ffeb49
Revises: 
Create Date: 2026-12-28 16:49:15.367695

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7f5a39ffeb49'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() :
    op.create_table('posts',
    sa.Column('id', sa.Integer(), nullable=False, primary_key=True),
    sa.Column('title', sa.String(), nullable=False),
   
    )
    pass


def downgrade() :
    op.drop_table('post')
    pass
