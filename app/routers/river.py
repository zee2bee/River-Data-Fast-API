from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.schemas.river import RiverCreate, RiverUpdate
from app.models.river import RiverData

router = APIRouter(prefix="/river", tags=["River"])


# ---------------- GET ALL ----------------


@router.get("/")
def get_all_river_data(db: Session = Depends(get_db)):
    rows = db.query(RiverData).all()

    result = {}

    for r in rows:
        date = r.date
        if date not in result:
            result[date] = {
                "date1": date,
                "indus": {"id": None, "level": None, "inflow": None, "outflow": None},
                "kabul": {"id": None, "inflow": None},
                "jhelum": {"id": None, "level": None, "inflow": None, "outflow": None},
                "chenab": {"id": None, "inflow": None},
                "system": {"id": None, "current": None, "last": None, "avg": None},
            }

        if r.river_name == "Indus at Tarbela":
            result[date]["indus"] = {
                "id": r.id,
                "level": r.water_level,
                "inflow": r.inflow,
                "outflow": r.outflow,
            }

        elif r.river_name == "Kabul at Nowshera":
            result[date]["kabul"] = {
                "id": r.id,
                "inflow": r.inflow,
            }

        elif r.river_name == "Jhelum at Mangla":
            result[date]["jhelum"] = {
                "id": r.id,
                "level": r.water_level,
                "inflow": r.inflow,
                "outflow": r.outflow,
            }

        elif r.river_name == "Chenab at Marala":
            result[date]["chenab"] = {
                "id": r.id,
                "inflow": r.inflow,
            }

        elif r.river_name == "System Inflows":
            result[date]["system"] = {
                "id": r.id,
                "current": r.current_year,
                "last": r.last_year,
                "avg": r.avg_10_years,
            }

    return list(result.values())


# ---------------- GET BY DATE ----------------


@router.get("/date/{date}")
def get_river_by_date(date: str, db: Session = Depends(get_db)):
    data = db.query(RiverData).filter(RiverData.date == date).all()

    if not data:
        raise HTTPException(status_code=404, detail="No data found")

    return {"success": True, "data": data}


# ---------------- UPDATE (ADMIN) ----------------


@router.put("/{id}")
def update_river_data(id: int, data: RiverUpdate, db: Session = Depends(get_db)):
    record = db.query(RiverData).filter(RiverData.id == id).first()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    if data.date is not None:
        record.date = str(data.date)

    if record.river_name == "Indus at Tarbela" and data.indus_tarbela:
        record.inflow = data.indus_tarbela.inflow
        record.outflow = data.indus_tarbela.outflow
        record.water_level = data.indus_tarbela.level

    elif record.river_name == "Kabul at Nowshera" and data.kabul_nowshera:
        record.inflow = data.kabul_nowshera.inflow

    elif record.river_name == "Jhelum at Mangla" and data.jhelum_mangla:
        record.inflow = data.jhelum_mangla.inflow
        record.outflow = data.jhelum_mangla.outflow
        record.water_level = data.jhelum_mangla.level

    elif record.river_name == "Chenab at Marala" and data.chenab_marala:
        record.inflow = data.chenab_marala.inflow

    elif record.river_name == "System Inflows" and data.system_inflows:
        record.current_year = data.system_inflows.current_year
        record.last_year = data.system_inflows.last_year
        record.avg_10_years = data.system_inflows.avg_10_years

    db.commit()
    return {"success": True, "message": "Updated"}


# ---------------- DELETE (ADMIN) ----------------


@router.delete("/{id}")
def delete_river_data(id: int, db: Session = Depends(get_db)):
    record = db.query(RiverData).filter(RiverData.id == id).first()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    db.delete(record)
    db.commit()
    return {"success": True, "message": "Deleted"}


# ---------------- CREATE (POST) ----------------


@router.post("/", status_code=201)
def create_river_data(data: RiverCreate, db: Session = Depends(get_db)):

    records = []

    if data.indus_tarbela:
        records.append(
            RiverData(
                date=str(data.date),
                river_name="Indus at Tarbela",
                inflow=data.indus_tarbela.inflow,
                outflow=data.indus_tarbela.outflow,
                water_level=data.indus_tarbela.level,
            )
        )

    if data.kabul_nowshera:
        records.append(
            RiverData(
                date=str(data.date),
                river_name="Kabul at Nowshera",
                inflow=data.kabul_nowshera.inflow,
            )
        )

    if data.jhelum_mangla:
        records.append(
            RiverData(
                date=str(data.date),
                river_name="Jhelum at Mangla",
                inflow=data.jhelum_mangla.inflow,
                outflow=data.jhelum_mangla.outflow,
                water_level=data.jhelum_mangla.level,
            )
        )

    if data.chenab_marala:
        records.append(
            RiverData(
                date=str(data.date),
                river_name="Chenab at Marala",
                inflow=data.chenab_marala.inflow,
            )
        )

    if data.system_inflows:
        records.append(
            RiverData(
                date=str(data.date),
                river_name="System Inflows",
                current_year=data.system_inflows.current_year,
                last_year=data.system_inflows.last_year,
                avg_10_years=data.system_inflows.avg_10_years,
            )
        )

    if not records:
        raise HTTPException(status_code=400, detail="No river data provided")

    db.add_all(records)
    db.commit()

    return {"success": True, "rows_inserted": len(records)}
