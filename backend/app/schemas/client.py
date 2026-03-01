from datetime import date
from typing import Optional
from pydantic import BaseModel, EmailStr

class ClientBase(BaseModel):
    dni: str
    first_name: str
    last_name: str
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    birth_date: date
    photo_url: Optional[str] = None
    branch_id: Optional[int] = None

class ClientCreate(ClientBase):
    pass

class ClientUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    photo_url: Optional[str] = None
    is_active: Optional[bool] = None

class ClientResponse(ClientBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True
