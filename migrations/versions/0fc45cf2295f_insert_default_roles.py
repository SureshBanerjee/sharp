"""Insert default roles

Revision ID: 0fc45cf2295f
Revises: 2a5c10c38470
Create Date: 2025-10-28 14:34:55.838946

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '0fc45cf2295f'
down_revision = '2a5c10c38470'
branch_labels = None
depends_on = None


def upgrade():
    connection = op.get_bind()

    # Default roles to insert
    default_roles = ['STUDENT', 'TEACHER', 'PRINCIPAL']

    for role in default_roles:
        connection.execute(
            sa.text("""
                INSERT INTO roles (name, created_at, updated_at)
                VALUES (:name, NOW(), NOW())
                ON CONFLICT (name) DO NOTHING;
            """),
            {"name": role},
        )


def downgrade():
    connection = op.get_bind()
    connection.execute(
        sa.text("DELETE FROM roles WHERE name IN ('STUDENT', 'TEACHER', 'PRINCIPAL');")
    )