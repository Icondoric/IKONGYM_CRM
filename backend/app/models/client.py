from sqlalchemy import Column, Integer, String, Date, Boolean
from app.db.database import Base

class Client(Base):
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, index=True)
    dni = Column(String, unique=True, index=True, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    phone = Column(String, nullable=True)
    email = Column(String, nullable=True)
    birth_date = Column(Date, nullable=False)
    photo_url = Column(String, nullable=True)
    branch_id = Column(Integer, nullable=True) # Soporte multi-sucursal futuro
    is_active = Column(Boolean, default=True)
