from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DamBase(BaseModel):
    name: str
    location: str
    inflow: float
    outflow: float
    water_level: float
    remarks: Optional[str] = None

class DamCreate(DamBase):
    pass

class DamUpdate(DamBase):
    pass

class DamRead(DamBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
