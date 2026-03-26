from fastapi import Depends
from sqlalchemy.orm import Session

from core.database import get_db
from models.comment import Comment


class CommentRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def create(self, content: str, task_id: int) -> Comment:
        comment = Comment(content=content, task_id=task_id)
        self.db.add(comment)
        self.db.commit()
        self.db.refresh(comment)
        return comment

    def get_all_by_task(self, task_id: int) -> list[Comment]:
        return self.db.query(Comment).filter(Comment.task_id == task_id).all()
