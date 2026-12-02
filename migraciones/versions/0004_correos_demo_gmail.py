"""Cambia los correos de las cuentas de demostración a @gmail.com.

Renombra las cuentas que ya existen (en Vercel/Neon y en bases locales), sin
tocar sus datos ni contraseñas. Si el correo nuevo ya lo usa otra cuenta, esa
fila se deja como está para no violar la restricción de correo único.

Revisión: 0004
Anterior: 0003
"""

import sqlalchemy as sa
from alembic import op

revision = "0004"
down_revision = "0003"
branch_labels = None
depends_on = None

CAMBIOS = {
    "admin@misfinanzas.test": "admin@gmail.com",
    "demo@misfinanzas.test": "juan@gmail.com",
    "espiga@misfinanzas.test": "espiga@gmail.com",
    "laura@misfinanzas.test": "laura@gmail.com",
    "contador@misfinanzas.test": "contador@gmail.com",
    "inactiva@misfinanzas.test": "inactiva@gmail.com",
}

RENOMBRAR = sa.text(
    "UPDATE usuarios SET email = :nuevo "
    "WHERE email = :viejo "
    "AND NOT EXISTS (SELECT 1 FROM usuarios WHERE email = :nuevo)"
)


def upgrade() -> None:
    conexion = op.get_bind()
    for viejo, nuevo in CAMBIOS.items():
        conexion.execute(RENOMBRAR, {"viejo": viejo, "nuevo": nuevo})


def downgrade() -> None:
    conexion = op.get_bind()
    for viejo, nuevo in CAMBIOS.items():
        conexion.execute(RENOMBRAR, {"viejo": nuevo, "nuevo": viejo})
