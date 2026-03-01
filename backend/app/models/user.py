from sqlalchemy import Column, Integer, String, Boolean
from app.db.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    role = Column(String, default="recepcionista", nullable=False)
    # role_id points to roles.id but managed manually to avoid FK constraint issues in SQLite
    role_id = Column(Integer, nullable=True)
    branch_id = Column(Integer, nullable=True)
    is_active = Column(Boolean, default=True)

