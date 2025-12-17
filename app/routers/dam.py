from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.models import Dam
from app.schemas.schemas import DamCreate, DamRead, DamUpdate

router = APIRouter(
    prefix="/dams",
    tags=["Dams"]
)


# Create Dam Entry
@router.post("/", response_model=DamRead)
def create_dam(data: DamCreate, db: Session = Depends(get_db)):
    new_dam = Dam(**data.dict())
    db.add(new_dam)
    db.commit()
    db.refresh(new_dam)
    return new_dam


# Get all dam records
@router.get("/", response_model=list[DamRead])
def get_dams(db: Session = Depends(get_db)):
    data = db.query(Dam).all()
    return data


# Get single dam record (for editing)
@router.get("/{dam_id}", response_model=DamRead)
def get_dam(dam_id: int, db: Session = Depends(get_db)):
    dam = db.query(Dam).filter(Dam.id == dam_id).first()
    if not dam:
        raise HTTPException(status_code=404, detail="Dam not found")
    return dam


# Update dam data
@router.put("/{dam_id}", response_model=DamRead)
def update_dam(dam_id: int, data: DamUpdate, db: Session = Depends(get_db)):
    dam = db.query(Dam).filter(Dam.id == dam_id).first()
    if not dam:
        raise HTTPException(status_code=404, detail="Dam not found")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(dam, key, value)

    db.commit()
    db.refresh(dam)
    return dam


# Delete dam entry
@router.delete("/{dam_id}")
def delete_dam(dam_id: int, db: Session = Depends(get_db)):
    dam = db.query(Dam).filter(Dam.id == dam_id).first()
    if not dam:
        raise HTTPException(status_code=404, detail="Dam not found")

    db.delete(dam)
    db.commit()
    return {"message": "Dam deleted successfully"}
