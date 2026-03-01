from sqlalchemy import Column, Integer, ForeignKey, DateTime, Boolean, String
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.database import Base

class AccessLog(Base):
    __tablename__ = "access_logs"

    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
    access_time = Column(DateTime, default=datetime.utcnow, nullable=False)
    access_granted = Column(Boolean, nullable=False)
    denial_reason = Column(String, nullable=True) # e.g. "Membresía Vencida", "No encontrado"

    client = relationship("Client")
