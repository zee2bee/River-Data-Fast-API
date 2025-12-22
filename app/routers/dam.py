from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.river import RiverData
from app.schemas.river import RiverDataCreate, RiverDataRead, RiverDataUpdate


router = APIRouter(prefix="/dams", tags=["Dams"])


def map_nested_to_flat(data: RiverDataCreate):
    return {
        "date": data.date,

        "indus_level": data.indus_tarbela.level_feet if data.indus_tarbela else None,
        "indus_inflow": data.indus_tarbela.inflow if data.indus_tarbela else None,
        "indus_outflow": data.indus_tarbela.outflow if data.indus_tarbela else None,

        "kabul_inflow": data.kabul_nowshera.inflow if data.kabul_nowshera else None,

        "jhelum_level": data.jhelum_mangla.level_feet if data.jhelum_mangla else None,
        "jhelum_inflow": data.jhelum_mangla.inflow if data.jhelum_mangla else None,
        "jhelum_outflow": data.jhelum_mangla.outflow if data.jhelum_mangla else None,

        "chenab_inflow": data.chenab_marala.inflow if data.chenab_marala else None,

        "system_current_year": data.system_inflows.current_year if data.system_inflows else None,
        "system_last_year": data.system_inflows.last_year if data.system_inflows else None,
        "system_10years_avg": data.system_inflows.avg_10_years if data.system_inflows else None,
    }


# ---------------- CREATE ----------------
@router.post("/", response_model=RiverDataRead)
def create_dam(data: RiverDataCreate, db: Session = Depends(get_db)):
    flat_data = map_nested_to_flat(data)
    new_entry = RiverData(**flat_data)
    db.add(new_entry)
    db.commit()
    db.refresh(new_entry)
    return new_entry


# ---------------- READ ----------------
@router.get("/", response_model=list[RiverDataRead])
def get_all(db: Session = Depends(get_db)):
    return db.query(RiverData).all()


@router.get("/{id}", response_model=RiverDataRead)
def get_one(id: int, db: Session = Depends(get_db)):
    obj = db.query(RiverData).filter(RiverData.id == id).first()
    if not obj:
        raise HTTPException(404, "Not found")
    return obj


# ---------------- UPDATE (ADMIN) ----------------
@router.put("/{id}", response_model=RiverDataRead)
def update_dam(id: int, data: RiverDataUpdate, db: Session = Depends(get_db)):
    obj = db.query(RiverData).filter(RiverData.id == id).first()
    if not obj:
        raise HTTPException(404, "Not found")

    flat_data = map_nested_to_flat(data)
    for k, v in flat_data.items():
        if v is not None:
            setattr(obj, k, v)

    db.commit()
    db.refresh(obj)
    return obj


# ---------------- DELETE (ADMIN) ----------------
@router.delete("/{id}")
def delete_dam(id: int, db: Session = Depends(get_db)):
    obj = db.query(RiverData).filter(RiverData.id == id).first()
    if not obj:
        raise HTTPException(404, "Not found")

    db.delete(obj)
    db.commit()
    return {"message": "Deleted successfully"}
