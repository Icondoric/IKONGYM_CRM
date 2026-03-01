from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base


class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)         # ej: "Recepcionista", "Entrenador"
    description = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)

    permissions = relationship("RolePermission", back_populates="role", cascade="all, delete-orphan")


class RolePermission(Base):
    """Controla qué puede hacer un Rol en cada módulo."""
    __tablename__ = "role_permissions"

    id = Column(Integer, primary_key=True, index=True)
    role_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    module = Column(String, nullable=False)  # "clients", "memberships", "pos", "access"

    can_view   = Column(Boolean, default=True)
    can_create = Column(Boolean, default=False)
    can_edit   = Column(Boolean, default=False)
    can_delete = Column(Boolean, default=False)

    role = relationship("Role", back_populates="permissions")
