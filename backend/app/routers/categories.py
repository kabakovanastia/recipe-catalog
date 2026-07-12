from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models import Category
from ..schemas import CategoryBase, CategoryResponse
from ..auth import require_admin

router = APIRouter(prefix="/api/categories", tags=["categories"])

@router.get("", response_model=List[CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    return db.query(Category).all()

@router.post("", response_model=CategoryResponse, dependencies=[Depends(require_admin)])
def create_category(cat_in: CategoryBase, db: Session = Depends(get_db)):
    category = Category(name=cat_in.name)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

@router.delete("/{cat_id}", dependencies=[Depends(require_admin)])
def delete_category(cat_id: int, db: Session = Depends(get_db)):
    category = db.query(Category).filter(Category.id == cat_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Категория не найдена")
    db.delete(category)
    db.commit()
    return {"message": "Категория удалена"}