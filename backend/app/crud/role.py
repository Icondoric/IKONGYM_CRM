from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.role import Role, RolePermission
from app.schemas.role import RoleCreate, RoleUpdate


def get_role(db: Session, role_id: int) -> Optional[Role]:
    return db.query(Role).filter(Role.id == role_id).first()


def get_role_by_name(db: Session, name: str) -> Optional[Role]:
    return db.query(Role).filter(Role.name == name).first()


def get_roles(db: Session, skip: int = 0, limit: int = 100) -> List[Role]:
    return db.query(Role).filter(Role.is_active == True).offset(skip).limit(limit).all()


def create_role(db: Session, role_in: RoleCreate) -> Role:
    db_role = Role(name=role_in.name, description=role_in.description)
    db.add(db_role)
    db.flush()  # para obtener el id

    for perm in role_in.permissions or []:
        db_perm = RolePermission(
            role_id=db_role.id,
            module=perm.module,
            can_view=perm.can_view,
            can_create=perm.can_create,
            can_edit=perm.can_edit,
            can_delete=perm.can_delete,
        )
        db.add(db_perm)

    db.commit()
    db.refresh(db_role)
    return db_role


def update_role(db: Session, db_role: Role, role_in: RoleUpdate) -> Role:
    if role_in.name is not None:
        db_role.name = role_in.name
    if role_in.description is not None:
        db_role.description = role_in.description

    if role_in.permissions is not None:
        # Reemplazar todos los permisos
        db.query(RolePermission).filter(RolePermission.role_id == db_role.id).delete()
        for perm in role_in.permissions:
            db_perm = RolePermission(
                role_id=db_role.id,
                module=perm.module,
                can_view=perm.can_view,
                can_create=perm.can_create,
                can_edit=perm.can_edit,
                can_delete=perm.can_delete,
            )
            db.add(db_perm)

    db.commit()
    db.refresh(db_role)
    return db_role


def delete_role(db: Session, db_role: Role) -> Role:
    db_role.is_active = False
    db.commit()
    db.refresh(db_role)
    return db_role
