from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth, categories, recipes, comments
from .models import Category
from .database import SessionLocal

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Каталог рецептов API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(categories.router)
app.include_router(recipes.router)
app.include_router(comments.router)

@app.on_event("startup")
def seed_categories():
    db = SessionLocal()
    if db.query(Category).count() == 0:
        default_cats = ["Завтраки", "Супы", "Салаты", "Горячие блюда", "Десерты", "Напитки", "Выпечка", "Быстрые рецепты"]
        for name in default_cats:
            db.add(Category(name=name))
        db.commit()
    db.close()