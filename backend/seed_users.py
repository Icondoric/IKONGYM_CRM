"""
Seed de usuarios de prueba - uno por cada rol configurado.
Ejecutar: python seed_users.py
"""
import sqlite3
import hashlib
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "gym.db")

# Usamos bcrypt via passlib si está disponible, sino SHA256 como fallback
try:
    from passlib.context import CryptContext
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    def hash_password(pw): return pwd_context.hash(pw)
except ImportError:
    import hashlib
    def hash_password(pw): return hashlib.sha256(pw.encode()).hexdigest()

TEST_USERS = [
    {
        "email": "recepcion@gymgojo.com",
        "full_name": "Ana García",
        "password": "recepcion2026",
        "role": "recepcionista",
        "role_name": "Recepcionista"
    },
    {
        "email": "entrenador@gymgojo.com",
        "full_name": "Carlos Martínez",
        "password": "entrenador2026",
        "role": "recepcionista",  # usa el campo role base
        "role_name": "Entrenador"
    },
]

def seed():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Fetch existing roles
    cursor.execute("SELECT id, name FROM roles")
    roles = {row[1]: row[0] for row in cursor.fetchall()}
    print(f"Roles en DB: {list(roles.keys())}")

    for user_data in TEST_USERS:
        # Check exists
        cursor.execute("SELECT id FROM users WHERE email = ?", (user_data["email"],))
        if cursor.fetchone():
            print(f"Usuario {user_data['email']} ya existe, saltando.")
            continue

        role_id = roles.get(user_data["role_name"])
        hashed_pw = hash_password(user_data["password"])

        cursor.execute("""
            INSERT INTO users (email, hashed_password, full_name, role, role_id, is_active)
            VALUES (?, ?, ?, ?, ?, 1)
        """, (user_data["email"], hashed_pw, user_data["full_name"], user_data["role"], role_id))

        print(f"✓ Usuario creado: {user_data['email']} / {user_data['password']} (Rol: {user_data['role_name']})")

    conn.commit()
    conn.close()

    print("\n--- CREDENCIALES DE PRUEBA ---")
    print("ADMINISTRADOR:")
    print("  Email:    admin@gymgojo.com")
    print("  Password: gymadmin2026")
    print()
    for u in TEST_USERS:
        print(f"{u['role_name'].upper()}:")
        print(f"  Email:    {u['email']}")
        print(f"  Password: {u['password']}")
        print()

if __name__ == "__main__":
    seed()
