from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class AccessRequest(BaseModel):
    client_dni: str

class AccessResponse(BaseModel):
    granted: bool
    client_name: Optional[str] = None
    message: str
    remaining_days: Optional[int] = None
    
class AccessLogResponse(BaseModel):
    id: int
    client_id: int
    access_time: datetime
    access_granted: bool
    denial_reason: Optional[str] = None

    class Config:
        from_attributes = True
