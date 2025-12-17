from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.models import Dam
from app.schemas.schemas import DamUpdate, DamRead

router = APIRouter(
    prefix="/admin/dams",
    tags=["Admin Dams"]
)

@router.put("/{dam_id}", response_model=DamRead)
def update_dam(dam_id: int, data: DamUpdate, db: Session = Depends(get_db)):
    dam = db.query(Dam).filter(Dam.id == dam_id).first()
    if not dam:
        raise HTTPException(status_code=404, detail="Not found")

    for k, v in data.dict().items():
        setattr(dam, k, v)

    db.commit()
    db.refresh(dam)
    return dam


@router.delete("/{dam_id}")
def delete_dam(dam_id: int, db: Session = Depends(get_db)):
    dam = db.query(Dam).filter(Dam.id == dam_id).first()
    if not dam:
        raise HTTPException(status_code=404, detail="Not found")

    db.delete(dam)
    db.commit()
    return {"message": "Deleted"}
