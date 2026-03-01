from sqlalchemy.orm import Session
from app.crud.user import create_user
from app.schemas.user import UserCreate
from app.crud.role import create_role, get_role_by_name
from app.schemas.role import RoleCreate, RolePermissionCreate

MODULES = ["clients", "memberships", "pos", "access"]

DEFAULT_ROLES = [
    {
        "name": "Recepcionista",
        "description": "Puede registrar clientes, cobrar membresías y operar el POS.",
        "permissions": [
            RolePermissionCreate(module="clients",     can_view=True,  can_create=True,  can_edit=True,  can_delete=False),
            RolePermissionCreate(module="memberships", can_view=True,  can_create=True,  can_edit=False, can_delete=False),
            RolePermissionCreate(module="pos",         can_view=True,  can_create=True,  can_edit=False, can_delete=False),
            RolePermissionCreate(module="access",      can_view=True,  can_create=True,  can_edit=False, can_delete=False),
        ]
    },
    {
        "name": "Entrenador",
        "description": "Puede ver clientes y acceso, pero no maneja cobros ni POS.",
        "permissions": [
            RolePermissionCreate(module="clients",     can_view=True,  can_create=False, can_edit=False, can_delete=False),
            RolePermissionCreate(module="memberships", can_view=True,  can_create=False, can_edit=False, can_delete=False),
            RolePermissionCreate(module="access",      can_view=True,  can_create=False, can_edit=False, can_delete=False),
        ]
    },
]

def init_db(db: Session) -> None:
    from app.models.user import User

    # Seed roles por defecto
    for role_data in DEFAULT_ROLES:
        if not get_role_by_name(db, name=role_data["name"]):
            create_role(db, role_in=RoleCreate(
                name=role_data["name"],
                description=role_data["description"],
                permissions=role_data["permissions"]
            ))
            print(f"Rol '{role_data['name']}' creado.")

    # Seed admin user
    admin = db.query(User).filter(User.email == "admin@gymgojo.com").first()
    if not admin:
        admin_in = UserCreate(
            email="admin@gymgojo.com",
            password="gymadmin2026",
            full_name="Super Admin",
            role="admin",
            branch_id=None
        )
        create_user(db, user=admin_in)
        print("Usuario Administrador creado: admin@gymgojo.com")
    else:
        print("El usuario Administrador ya existía, saltando fase de semilla.")

