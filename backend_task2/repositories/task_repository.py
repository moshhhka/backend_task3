from fastapi import Depends
from sqlalchemy.orm import Session

from core.database import get_db
from models.task import Task


class TaskRepository:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def create(self, title: str, description: str, owner_id: int) -> Task:
        task = Task(title=title, description=description, owner_id=owner_id)
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def get_all_by_owner(self, owner_id: int) -> list[Task]:
        return self.db.query(Task).filter(Task.owner_id == owner_id).all()

    def get_by_id_for_owner(self, task_id: int, owner_id: int) -> Task | None:
        return self.db.query(Task).filter(Task.id == task_id, Task.owner_id == owner_id).first()

    def update(self, task: Task, title: str, description: str) -> Task:
        task.title = title
        task.description = description
        self.db.commit()
        self.db.refresh(task)
        return task

    def delete(self, task: Task) -> None:
        self.db.delete(task)
        self.db.commit()
