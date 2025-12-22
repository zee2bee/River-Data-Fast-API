from pydantic import BaseModel
from typing import Optional


# =========================
# DAM SCHEMAS
# =========================

class DamBase(BaseModel):
    name: str
    location: str
    inflow: float
    outflow: float
    water_level: float
    remarks: Optional[str] = None


class DamCreate(DamBase):
    pass


class DamUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None
    inflow: Optional[float] = None
    outflow: Optional[float] = None
    water_level: Optional[float] = None
    remarks: Optional[str] = None


class DamRead(DamBase):
    id: int

    class Config:
        from_attributes = True
