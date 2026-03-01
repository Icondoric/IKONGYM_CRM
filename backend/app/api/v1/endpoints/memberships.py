from typing import Any, List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db, get_current_active_user, get_current_admin_user
from app.models.user import User
from app.schemas.membership import MembershipTypeCreate, MembershipTypeResponse, PaymentCreate, PaymentResponse
from app.crud import membership as crud_membership

router = APIRouter()

# --- MEMBERSHIP TYPES ---
@router.get("/types", response_model=List[MembershipTypeResponse])
def read_membership_types(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
) -> Any:
    return crud_membership.get_membership_types(db, skip=skip, limit=limit)

@router.post("/types", response_model=MembershipTypeResponse)
def create_membership_type(
    *,
    db: Session = Depends(get_db),
    type_in: MembershipTypeCreate,
    current_user: User = Depends(get_current_admin_user), # SOLO ADMIN
) -> Any:
    return crud_membership.create_membership_type(db, obj_in=type_in)

# --- PAYMENTS ---
@router.post("/payments", response_model=PaymentResponse)
def create_payment(
    *,
    db: Session = Depends(get_db),
    payment_in: PaymentCreate,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    # La lógica de cálculo de expiración está en el CRUD
    return crud_membership.create_payment(db, obj_in=payment_in, user_id=current_user.id)

@router.get("/payments/client/{client_id}", response_model=List[PaymentResponse])
def read_client_payments(
    client_id: int,
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
) -> Any:
    return crud_membership.get_payments_by_client(db, client_id=client_id, skip=skip, limit=limit)
