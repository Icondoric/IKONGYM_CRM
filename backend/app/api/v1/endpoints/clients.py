from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_active_user, get_current_admin_user
from app.models.user import User
from app.schemas.client import ClientCreate, ClientUpdate, ClientResponse
from app.crud import client as crud_client

router = APIRouter()

@router.get("/", response_model=List[ClientResponse])
def read_clients(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Recuperar todos los clientes del gimnasio.
    Accesible para Recepcionistas y Admins.
    """
    clients = crud_client.get_clients(db, skip=skip, limit=limit)
    return clients

@router.post("/", response_model=ClientResponse)
def create_client(
    *,
    db: Session = Depends(get_db),
    client_in: ClientCreate,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Registrar un cliente nuevo. 
    Accesible por ambos roles.
    """
    client = crud_client.get_client_by_dni(db, dni=client_in.dni)
    if client:
        raise HTTPException(
            status_code=400,
            detail="The client with this DNI already exists in the system.",
        )
    client = crud_client.create_client(db, client=client_in)
    return client

@router.put("/{client_id}", response_model=ClientResponse)
def update_client(
    *,
    db: Session = Depends(get_db),
    client_id: int,
    client_in: ClientUpdate,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    """
    Actualizar la información de un cliente (Email, Nombre, Etc).
    """
    client = crud_client.get_client(db, client_id=client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    client = crud_client.update_client(db, db_client=client, client_in=client_in)
    return client

@router.delete("/{client_id}", response_model=ClientResponse)
def delete_client(
    *,
    db: Session = Depends(get_db),
    client_id: int,
    current_user: User = Depends(get_current_admin_user), # SOLO ADMIN
) -> Any:
    """
    Soft-Delete de un Cliente (Marcarlo como Inactivo/Eliminado).
    RESTRICCIÓN: Solo el Administrador puede eliminar.
    """
    client = crud_client.get_client(db, client_id=client_id)
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")
    client = crud_client.delete_client(db, db_client=client)
    return client
