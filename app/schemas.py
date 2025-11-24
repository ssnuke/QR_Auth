from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    serial_number: Optional[str] = None

class ItemOut(BaseModel):
    id: int
    name: str
    description: Optional[str]
    serial_number: Optional[str]
    auth_code: str
    qr_filename: Optional[str]
    status: str
    created_at: datetime
    last_scanned_at: Optional[datetime]

    class Config:
        orm_mode = True

class VerifyOut(BaseModel):
    id: int
    name: str
    status: str
    created_at: datetime
    last_scanned_at: Optional[datetime]

    class Config:
        orm_mode = True

class StatusUpdate(BaseModel):
    status: str
