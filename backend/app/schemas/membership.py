from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class MembershipTypeBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    duration_days: int

class MembershipTypeCreate(MembershipTypeBase):
    pass

class MembershipTypeResponse(MembershipTypeBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True

class PaymentBase(BaseModel):
    client_id: int
    membership_type_id: int
    amount_paid: float
    notes: Optional[str] = None

class PaymentCreate(PaymentBase):
    pass

class PaymentResponse(PaymentBase):
    id: int
    payment_date: datetime
    valid_until: datetime
    recorded_by_id: int

    class Config:
        from_attributes = True
