from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.database import get_db
# app/routers/river.py
from app.schemas.river import RiverCreate
from app.models.river import RiverData

router = APIRouter(
    prefix="/river",
    tags=["River"]
)

@router.post("/", status_code=201)
def create_river_data(data: RiverCreate, db: Session = Depends(get_db)):

    records = []

    if data.indus_tarbela:
        records.append(RiverData(
            date=data.date,
            name="Indus at Tarbela",
            inflow=data.indus_tarbela.inflow,
            outflow=data.indus_tarbela.outflow,
            water_level=data.indus_tarbela.level_feet
        ))

    if data.kabul_nowshera:
        records.append(RiverData(
            date=data.date,
            name="Kabul at Nowshera",
            inflow=data.kabul_nowshera.inflow
        ))

    if data.jhelum_mangla:
        records.append(RiverData(
            date=data.date,
            name="Jhelum at Mangla",
            inflow=data.jhelum_mangla.inflow,
            outflow=data.jhelum_mangla.outflow,
            water_level=data.jhelum_mangla.level_feet
        ))

    if data.chenab_marala:
        records.append(RiverData(
            date=data.date,
            name="Chenab at Marala",
            inflow=data.chenab_marala.inflow
        ))

    if data.system_inflows:
        records.append(RiverData(
            date=data.date,
            name="System Inflows",
            inflow=data.system_inflows.current_year,
            outflow=data.system_inflows.last_year,
            water_level=data.system_inflows.avg_10_years
        ))

    if not records:
        raise HTTPException(status_code=400, detail="No river data provided")

    db.add_all(records)
    db.commit()

    return {
        "success": True,
        "rows_inserted": len(records)
    }
