from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Recipe, User
from ..schemas import RecipeCreate, RecipeResponse
from ..auth import require_admin

router = APIRouter(prefix="/api/recipes", tags=["recipes"])

@router.get("", response_model=List[RecipeResponse])
def get_recipes(
    search: Optional[str] = None,
    category_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Recipe)
    if category_id:
        query = query.filter(Recipe.category_id == category_id)
    if search:
        query = query.filter(Recipe.title.ilike(f"%{search}%"))
    return query.order_by(Recipe.created_at.desc()).all()

@router.get("/{recipe_id}", response_model=RecipeResponse)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Рецепт не найден")
    return recipe

@router.post("", response_model=RecipeResponse, dependencies=[Depends(require_admin)])
def create_recipe(recipe_in: RecipeCreate, db: Session = Depends(get_db)):
    recipe = Recipe(**recipe_in.model_dump())
    db.add(recipe)
    db.commit()
    db.refresh(recipe)
    return recipe

@router.put("/{recipe_id}", response_model=RecipeResponse, dependencies=[Depends(require_admin)])
def update_recipe(recipe_id: int, recipe_in: RecipeCreate, db: Session = Depends(get_db)):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Рецепт не найден")
    for key, value in recipe_in.model_dump().items():
        setattr(recipe, key, value)
    db.commit()
    db.refresh(recipe)
    return recipe

@router.delete("/{recipe_id}", dependencies=[Depends(require_admin)])
def delete_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Рецепт не найден")
    db.delete(recipe)
    db.commit()
    return {"message": "Рецепт удален"}