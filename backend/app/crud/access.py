from datetime import datetime
from sqlalchemy.orm import Session
from app.models.client import Client
from app.models.membership import Payment
from app.models.access import AccessLog
from app.schemas.access import AccessResponse

def verify_access_by_dni(db: Session, dni: str) -> AccessResponse:
    # 1. Buscar al cliente
    client = db.query(Client).filter(Client.dni == dni).first()
    
    if not client:
        # Registrar Intento Fallido (Usuario Desconocido)
        # Como no hay ID, no se vincula. (Para efectos prácticos, podríamos requerir ClientID, pero dejaremos el log suelto o ignorado)
        return AccessResponse(
            granted=False,
            message="Error: Cliente no encontrado en el sistema."
        )

    if not client.is_active:
         log = AccessLog(client_id=client.id, access_granted=False, denial_reason="Cliente Inactivo")
         db.add(log)
         db.commit()
         return AccessResponse(
             granted=False,
             client_name=f"{client.first_name} {client.last_name}",
             message="Acceso Denegado: Cliente marcado como Inactivo."
         )

    # 2. Buscar membresía activa actual
    now = datetime.utcnow()
    active_payment = db.query(Payment).filter(
        Payment.client_id == client.id,
        Payment.valid_until >= now
    ).order_by(Payment.valid_until.desc()).first()

    if not active_payment:
         log = AccessLog(client_id=client.id, access_granted=False, denial_reason="Membresía Vencida o Inexistente")
         db.add(log)
         db.commit()
         return AccessResponse(
             granted=False,
             client_name=f"{client.first_name} {client.last_name}",
             message="Acceso Denegado: Su membresía ha expirado o no ha sido registrada."
         )

    # 3. Acceso Permitido
    delta = active_payment.valid_until - now
    remaining_days = delta.days

    log = AccessLog(client_id=client.id, access_granted=True)
    db.add(log)
    db.commit()

    return AccessResponse(
        granted=True,
        client_name=f"{client.first_name} {client.last_name}",
        message="¡Bienvenido al Gimnasio!",
        remaining_days=remaining_days
    )
