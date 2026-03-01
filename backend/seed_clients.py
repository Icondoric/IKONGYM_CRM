import asyncio
from app.db.database import SessionLocal
from app.crud.client import create_client
from app.schemas.client import ClientCreate

def seed_clients():
    db = SessionLocal()
    
    # Check if there are any clients
    from app.models.client import Client
    existing = db.query(Client).first()
    if existing:
        print("Ya existen clientes en la DB. Saltando semilla.")
        db.close()
        return

    print("Inyectando 3 clientes de prueba...")
    clients = [
        ClientCreate(dni="11111111", first_name="Juan", last_name="Perez", email="juan@mail.com", phone="555-1111", birth_date="1990-01-01"),
        ClientCreate(dni="22222222", first_name="Maria", last_name="Gomez", email="maria@mail.com", phone="555-2222", birth_date="1992-05-12"),
        ClientCreate(dni="33333333", first_name="Carlos", last_name="Ruiz", email="carlos@mail.com", phone="555-3333", birth_date="1985-11-20")
    ]
    
    for c in clients:
        create_client(db, c)
        
    print("Inyección exitosa.")
    db.close()

if __name__ == "__main__":
    seed_clients()
