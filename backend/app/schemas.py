from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr
from .models import RoleEnum

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    role: RoleEnum
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

class CategoryBase(BaseModel):
    name: str

class CategoryResponse(CategoryBase):
    id: int
    class Config:
        from_attributes = True

class CommentCreate(BaseModel):
    text: str

class CommentResponse(BaseModel):
    id: int
    text: str
    created_at: datetime
    author: UserResponse
    class Config:
        from_attributes = True

class RecipeCreate(BaseModel):
    title: str
    description: str
    ingredients: str
    steps: str
    image_url: Optional[str] = None
    category_id: int

class RecipeResponse(RecipeCreate):
    id: int
    created_at: datetime
    category: CategoryResponse
    comments: List[CommentResponse] = []
    class Config:
        from_attributes = True