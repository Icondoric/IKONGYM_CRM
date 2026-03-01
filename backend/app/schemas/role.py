from pydantic import BaseModel
from typing import Optional, List


class RolePermissionBase(BaseModel):
    module: str
    can_view: bool = True
    can_create: bool = False
    can_edit: bool = False
    can_delete: bool = False


class RolePermissionCreate(RolePermissionBase):
    pass


class RolePermissionResponse(RolePermissionBase):
    id: int
    role_id: int

    class Config:
        from_attributes = True


class RoleBase(BaseModel):
    name: str
    description: Optional[str] = None


class RoleCreate(RoleBase):
    permissions: Optional[List[RolePermissionCreate]] = []


class RoleUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    permissions: Optional[List[RolePermissionCreate]] = None


class RoleResponse(RoleBase):
    id: int
    is_active: bool
    permissions: List[RolePermissionResponse] = []

    class Config:
        from_attributes = True
