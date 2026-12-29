"""add user table

Revision ID: cb55c44809d5
Revises: a87b3c210f6b
Create Date: 2026-12-28 17:12:27.772051

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cb55c44809d5'
down_revision: Union[str, Sequence[str], None] = 'a87b3c210f6b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.create_table('users',
    sa.Column('id', sa.Integer(), nullable=False, ),
    sa.Column('email', sa.String(), nullable=False, ),
    sa.Column('password', sa.String(), nullable=False),         
    sa.Column('created_at', sa.TIMESTAMP(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('email')
    )
    pass


def downgrade() :
    op.drop_table('users')
    pass
