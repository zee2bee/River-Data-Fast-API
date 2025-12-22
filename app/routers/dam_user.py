from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.models import Dam
from app.schemas.schemas import DamCreate, DamRead, DamUpdate


router = APIRouter(
    prefix="/user/dams",
    tags=["User Dams"]
)

# Create dam data (mobile user)
@router.post("/", response_model=DamRead)
def create_dam(data: DamCreate, db: Session = Depends(get_db)):
    dam = Dam(**data.dict())
    db.add(dam)
    db.commit()
    db.refresh(dam)
    return dam

# View dam list
@router.get("/", response_model=list[DamRead])
def get_dams(db: Session = Depends(get_db)):
    return db.query(Dam).all()
