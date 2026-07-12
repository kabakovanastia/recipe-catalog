from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Comment, User, RoleEnum
from ..schemas import CommentCreate, CommentResponse
from ..auth import require_user

router = APIRouter(prefix="/api/comments", tags=["comments"])

@router.post("/{recipe_id}", response_model=CommentResponse)
def add_comment(recipe_id: int, comment_in: CommentCreate, db: Session = Depends(get_db), user: User = Depends(require_user)):
    comment = Comment(text=comment_in.text, recipe_id=recipe_id, user_id=user.id)
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment

@router.delete("/{comment_id}")
def delete_comment(comment_id: int, db: Session = Depends(get_db), user: User = Depends(require_user)):
    comment = db.query(Comment).filter(Comment.id == comment_id).first()
    if not comment:
        raise HTTPException(status_code=404, detail="Комментарий не найден")
    if comment.user_id != user.id and user.role != RoleEnum.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Нет прав на удаление комментария")
    db.delete(comment)
    db.commit()
    return {"message": "Комментарий удален"}