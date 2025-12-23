from pydantic import BaseModel
from typing import Optional
from datetime import date

# -------- NESTED --------

class IndusTarbela(BaseModel):
    inflow: Optional[float] = None
    outflow: Optional[float] = None
    level: Optional[float] = None

class KabulNowshera(BaseModel):
    inflow: Optional[float] = None

class JhelumMangla(BaseModel):
    inflow: Optional[float] = None
    outflow: Optional[float] = None
    level: Optional[float] = None

class ChenabMarala(BaseModel):
    inflow: Optional[float] = None

class SystemInflows(BaseModel):
    current_year: Optional[float] = None
    last_year: Optional[float] = None
    avg_10_years: Optional[float] = None


# -------- CREATE --------
# frontend user se date poochta hai ✔
# backend date ko proper type mein accept karega ✔

class RiverCreate(BaseModel):
    date: date
    indus_tarbela: Optional[IndusTarbela] = None
    kabul_nowshera: Optional[KabulNowshera] = None
    jhelum_mangla: Optional[JhelumMangla] = None
    chenab_marala: Optional[ChenabMarala] = None
    system_inflows: Optional[SystemInflows] = None


# -------- UPDATE --------
# admin sirf river values update karega (date optional)

class RiverUpdate(BaseModel):
    date: Optional[date] = None
    indus_tarbela: Optional[IndusTarbela] = None
    kabul_nowshera: Optional[KabulNowshera] = None
    jhelum_mangla: Optional[JhelumMangla] = None
    chenab_marala: Optional[ChenabMarala] = None
    system_inflows: Optional[SystemInflows] = None
