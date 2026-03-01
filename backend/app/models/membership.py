from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.database import Base

class MembershipType(Base):
    __tablename__ = "membership_types"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False) # e.g., Mensualidad, Anualidad, Pase Diario
    description = Column(String, nullable=True)
    price = Column(Float, nullable=False)
    duration_days = Column(Integer, nullable=False) # e.g., 30 para meses, 1 para pase
    is_active = Column(Boolean, default=True)

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
    membership_type_id = Column(Integer, ForeignKey("membership_types.id"), nullable=False)
    amount_paid = Column(Float, nullable=False)
    payment_date = Column(DateTime, default=datetime.utcnow, nullable=False)
    valid_until = Column(DateTime, nullable=False)
    notes = Column(String, nullable=True)
    recorded_by_id = Column(Integer, ForeignKey("users.id")) # Cajero que hizo el cobro

    client = relationship("Client", backref="payments")
    membership_type = relationship("MembershipType")
    # recorded_by es una FK numérica; no ORM relationship para evitar ambiguedad

