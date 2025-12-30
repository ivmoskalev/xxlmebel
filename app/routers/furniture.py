from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Furniture
from app.schemas import FurnitureOut

router = APIRouter(prefix="/furniture", tags=["furniture"])


@router.get("/", response_model=list[FurnitureOut])
def list_furniture(
    category: str | None = None,
    db: Session = Depends(get_db),
) -> list[Furniture]:
    query = select(Furniture)
    if category:
        query = query.where(Furniture.category == category)
    return list(db.scalars(query).all())


@router.get("/{furniture_id}/", response_model=FurnitureOut)
def get_furniture(
    furniture_id: int,
    db: Session = Depends(get_db),
) -> Furniture:
    furniture = db.get(Furniture, furniture_id)
    if not furniture:
        raise HTTPException(status_code=404, detail="Furniture not found")
    return furniture
