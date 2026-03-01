from datetime import datetime, timedelta
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.membership import MembershipType, Payment
from app.schemas.membership import MembershipTypeCreate, PaymentCreate
from fastapi import HTTPException

# Membership Types CRUD
def get_membership_types(db: Session, skip: int = 0, limit: int = 100) -> List[MembershipType]:
    return db.query(MembershipType).filter(MembershipType.is_active == True).offset(skip).limit(limit).all()

def create_membership_type(db: Session, obj_in: MembershipTypeCreate) -> MembershipType:
    db_obj = MembershipType(**obj_in.model_dump())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

# Payments CRUD and Business Logic
def get_payments_by_client(db: Session, client_id: int, skip: int = 0, limit: int = 100) -> List[Payment]:
    return db.query(Payment).filter(Payment.client_id == client_id).order_by(Payment.payment_date.desc()).offset(skip).limit(limit).all()

def create_payment(db: Session, obj_in: PaymentCreate, user_id: int) -> Payment:
    # 1. Fetch Membership Type to get duration
    m_type = db.query(MembershipType).filter(MembershipType.id == obj_in.membership_type_id).first()
    if not m_type:
        raise HTTPException(status_code=404, detail="Membership Type not found")
        
    # 2. Check if client has an active membership already to extend it, otherwise start from today
    latest_payment = db.query(Payment).filter(Payment.client_id == obj_in.client_id).order_by(Payment.valid_until.desc()).first()
    
    start_date = datetime.utcnow()
    if latest_payment and latest_payment.valid_until > start_date:
        start_date = latest_payment.valid_until # Extend from expiration date
        
    valid_until = start_date + timedelta(days=m_type.duration_days)

    db_obj = Payment(
        client_id=obj_in.client_id,
        membership_type_id=obj_in.membership_type_id,
        amount_paid=obj_in.amount_paid,
        valid_until=valid_until,
        notes=obj_in.notes,
        recorded_by_id=user_id
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj
