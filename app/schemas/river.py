from pydantic import BaseModel
from typing import Optional

# -------- NESTED --------

class IndusTarbela(BaseModel):
    inflow: Optional[float]
    outflow: Optional[float]
    level: Optional[float]

class KabulNowshera(BaseModel):
    inflow: Optional[float]

class JhelumMangla(BaseModel):
    inflow: Optional[float]
    outflow: Optional[float]
    level: Optional[float]

class ChenabMarala(BaseModel):
    inflow: Optional[float]

class SystemInflows(BaseModel):
    current_year: Optional[float]
    last_year: Optional[float]
    avg_10_years: Optional[float]

# -------- CREATE --------

class RiverCreate(BaseModel):
    date: str
    indus_tarbela: Optional[IndusTarbela]
    kabul_nowshera: Optional[KabulNowshera]
    jhelum_mangla: Optional[JhelumMangla]
    chenab_marala: Optional[ChenabMarala]
    system_inflows: Optional[SystemInflows]

# -------- UPDATE --------

class RiverUpdate(BaseModel):
    inflow: Optional[float]
    outflow: Optional[float]
    water_level: Optional[float]
    date: Optional[str]
