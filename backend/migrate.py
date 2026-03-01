"""
Script de migracion ligera (sin Alembic):
- Añade role_id a users si no existe
- Crea las tablas role y role_permissions si no existen
- Siembra roles por defecto
"""
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "gym.db")

def migrate():
    print(f"Migrando: {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # 1. Listar columnas de users
    cursor.execute("PRAGMA table_info(users)")
    cols = [row[1] for row in cursor.fetchall()]
    print(f"Columnas actuales en users: {cols}")

    if "role_id" not in cols:
        cursor.execute("ALTER TABLE users ADD COLUMN role_id INTEGER")
        print("Columna role_id añadida a users.")
    else:
        print("Columna role_id ya existe.")

    conn.commit()

    # 2. Crear tablas de roles si no existen
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS roles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name VARCHAR NOT NULL UNIQUE,
        description VARCHAR,
        is_active BOOLEAN DEFAULT 1
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS role_permissions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        role_id INTEGER NOT NULL,
        module VARCHAR NOT NULL,
        can_view BOOLEAN DEFAULT 1,
        can_create BOOLEAN DEFAULT 0,
        can_edit BOOLEAN DEFAULT 0,
        can_delete BOOLEAN DEFAULT 0,
        FOREIGN KEY (role_id) REFERENCES roles(id)
    )
    """)
    conn.commit()
    print("Tablas roles y role_permissions listas.")

    # 3. Sembrar roles por defecto
    default_roles = [
        {
            "name": "Recepcionista",
            "description": "Acceso completo a recepción",
            "permissions": [
                ("clients",     True, True,  True,  False),
                ("memberships", True, True,  False, False),
                ("pos",         True, True,  False, False),
                ("access",      True, True,  False, False),
            ]
        },
        {
            "name": "Entrenador",
            "description": "Solo puede ver clientes y acceso",
            "permissions": [
                ("clients",     True, False, False, False),
                ("memberships", True, False, False, False),
                ("access",      True, False, False, False),
            ]
        },
    ]

    for role in default_roles:
        cursor.execute("SELECT id FROM roles WHERE name = ?", (role["name"],))
        existing = cursor.fetchone()
        if not existing:
            cursor.execute(
                "INSERT INTO roles (name, description) VALUES (?, ?)",
                (role["name"], role["description"])
            )
            role_id = cursor.lastrowid
            for perm in role["permissions"]:
                cursor.execute(
                    "INSERT INTO role_permissions (role_id, module, can_view, can_create, can_edit, can_delete) VALUES (?, ?, ?, ?, ?, ?)",
                    (role_id, perm[0], perm[1], perm[2], perm[3], perm[4])
                )
            print(f"Rol '{role['name']}' creado con {len(role['permissions'])} permisos.")
        else:
            print(f"Rol '{role['name']}' ya existe.")

    conn.commit()
    conn.close()
    print("Migración completada exitosamente.")

if __name__ == "__main__":
    migrate()
