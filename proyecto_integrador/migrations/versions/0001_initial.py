"""Initial relational schema for users, boards and tasks."""
from alembic import op
import sqlalchemy as sa

revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table("usuarios", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("usuario", sa.String(30), nullable=False), sa.Column("password_hash", sa.String(255), nullable=False), sa.Column("rol", sa.String(10), nullable=False, server_default="user"), sa.UniqueConstraint("usuario"))
    op.create_index("ix_usuarios_usuario", "usuarios", ["usuario"], unique=True)
    op.create_table("tableros", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("nombre", sa.String(80), nullable=False), sa.Column("descripcion", sa.Text(), nullable=False, server_default=""), sa.Column("tareas_count", sa.Integer(), nullable=False, server_default="0"), sa.Column("usuario_id", sa.Integer(), sa.ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False))
    op.create_index("ix_tableros_usuario_id", "tableros", ["usuario_id"])
    op.create_table("tareas", sa.Column("id", sa.Integer(), primary_key=True), sa.Column("tablero_id", sa.Integer(), sa.ForeignKey("tableros.id", ondelete="CASCADE"), nullable=False), sa.Column("titulo", sa.String(120), nullable=False), sa.Column("estado", sa.String(20), nullable=False, server_default="pendiente"), sa.Column("prioridad", sa.String(10), nullable=False, server_default="media"), sa.Column("fecha_limite", sa.String(10)), sa.CheckConstraint("estado IN ('pendiente','en_progreso','hecha')", name="ck_tarea_estado"), sa.CheckConstraint("prioridad IN ('baja','media','alta')", name="ck_tarea_prioridad"))
    op.create_index("ix_tareas_tablero_id", "tareas", ["tablero_id"])


def downgrade():
    op.drop_index("ix_tareas_tablero_id", table_name="tareas")
    op.drop_table("tareas")
    op.drop_index("ix_tableros_usuario_id", table_name="tableros")
    op.drop_table("tableros")
    op.drop_index("ix_usuarios_usuario", table_name="usuarios")
    op.drop_table("usuarios")
