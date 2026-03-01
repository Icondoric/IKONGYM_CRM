from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_admin_user
from app.models.user import User
from app.schemas.role import RoleCreate, RoleUpdate, RoleResponse
from app.crud import role as crud_role

router = APIRouter()


@router.get("/", response_model=List[RoleResponse])
def read_roles(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user),
) -> Any:
    """Listar todos los roles activos. Solo Admin."""
    return crud_role.get_roles(db)


@router.post("/", response_model=RoleResponse)
def create_role(
    *,
    db: Session = Depends(get_db),
    role_in: RoleCreate,
    current_user: User = Depends(get_current_admin_user),
) -> Any:
    """Crear un nuevo rol con sus permisos por módulo. Solo Admin."""
    existing = crud_role.get_role_by_name(db, name=role_in.name)
    if existing:
        raise HTTPException(status_code=400, detail="Ya existe un rol con ese nombre.")
    return crud_role.create_role(db, role_in=role_in)


@router.put("/{role_id}", response_model=RoleResponse)
def update_role(
    *,
    db: Session = Depends(get_db),
    role_id: int,
    role_in: RoleUpdate,
    current_user: User = Depends(get_current_admin_user),
) -> Any:
    """Actualizar un rol y/o sus permisos. Solo Admin."""
    role = crud_role.get_role(db, role_id=role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Rol no encontrado.")
    return crud_role.update_role(db, db_role=role, role_in=role_in)


@router.delete("/{role_id}", response_model=RoleResponse)
def delete_role(
    *,
    db: Session = Depends(get_db),
    role_id: int,
    current_user: User = Depends(get_current_admin_user),
) -> Any:
    """Desactivar un rol. Solo Admin."""
    role = crud_role.get_role(db, role_id=role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Rol no encontrado.")
    return crud_role.delete_role(db, db_role=role)
