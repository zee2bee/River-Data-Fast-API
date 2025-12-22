from pydantic import BaseModel
from typing import Optional

# ------------------------
# Nested Schemas
# ------------------------

class IndusTarbela(BaseModel):
    level_feet: Optional[float]
    inflow: Optional[float]
    outflow: Optional[float]


class KabulNowshera(BaseModel):
    inflow: Optional[float]


class JhelumMangla(BaseModel):
    level_feet: Optional[float]
    inflow: Optional[float]
    outflow: Optional[float]


class ChenabMarala(BaseModel):
    inflow: Optional[float]


class SystemInflows(BaseModel):
    current_year: Optional[float]
    last_year: Optional[float]
    avg_10_years: Optional[float]


# ------------------------
# Main Schemas
# ------------------------

class RiverDataCreate(BaseModel):
    date: str
    indus_tarbela: Optional[IndusTarbela]
    kabul_nowshera: Optional[KabulNowshera]
    jhelum_mangla: Optional[JhelumMangla]
    chenab_marala: Optional[ChenabMarala]
    system_inflows: Optional[SystemInflows]


class RiverDataUpdate(RiverDataCreate):
    pass


class RiverDataRead(RiverDataCreate):
    id: int

    class Config:
        from_attributes = True
