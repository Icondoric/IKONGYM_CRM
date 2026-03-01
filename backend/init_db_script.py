import asyncio
from app.db.database import engine, Base
from app.db.init_db import init_db
from app.db.database import SessionLocal

# Import All Models here to ensure Base.metadata registers them
from app.models.user import User
from app.models.client import Client
from app.models.membership import MembershipType, Payment
from app.models.access import AccessLog
from app.models.role import Role, RolePermission
from app.models import pos as pos_models

async def main():
    print("Iniciando creación de Tablas locales (SQLite)...")
    Base.metadata.create_all(bind=engine)
    print("Tablas creadas con éxito.")
    
    print("Inyectando Semilla de Super Administrador...")
    db = SessionLocal()
    init_db(db)
    db.close()
    print("Base de datos inicializada de forma segura.")

if __name__ == "__main__":
    asyncio.run(main())
