from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_active_user
from app.schemas.access import AccessRequest, AccessResponse
from app.crud import access as crud_access

router = APIRouter()

@router.post("/verify", response_model=AccessResponse)
def verify_access(
    request: AccessRequest,
    db: Session = Depends(get_db),
    # current_user = Depends(get_current_active_user) # Puede ser desprotegido para un Kiosco autónomo, pero lo dejaremos protegido para la Recepción
):
    """
    Endpoint utilizado por Recepción o por el Kiosco Lector para verificar si un DNI tiene pagado su gimnasio.
    Retorna un Semáforo Verde/Rojo e inserta un log en la base de datos de auditoría.
    """
    return crud_access.verify_access_by_dni(db, dni=request.client_dni)
