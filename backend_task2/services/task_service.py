from fastapi import Depends

from core.exceptions import TaskNotFound
from models.user import User
from repositories import TaskRepository
from schemas.task import TaskCreate, TaskUpdate


class TaskService:
    def __init__(self, repository: TaskRepository = Depends()):
        self.repo = repository

    def create_task(self, payload: TaskCreate, user: User):
        return self.repo.create(
            title=payload.title,
            description=payload.description,
            owner_id=user.id,
        )

    def get_tasks(self, user: User):
        return self.repo.get_all_by_owner(owner_id=user.id)

    def get_task(self, task_id: int, user: User):
        task = self.repo.get_by_id_for_owner(task_id=task_id, owner_id=user.id)
        if not task:
            raise TaskNotFound(task_id)
        return task

    def update_task(self, task_id: int, payload: TaskUpdate, user: User):
        task = self.repo.get_by_id_for_owner(task_id=task_id, owner_id=user.id)
        if not task:
            raise TaskNotFound(task_id)
        return self.repo.update(task, title=payload.title, description=payload.description)

    def delete_task(self, task_id: int, user: User):
        task = self.repo.get_by_id_for_owner(task_id=task_id, owner_id=user.id)
        if not task:
            raise TaskNotFound(task_id)
        self.repo.delete(task)
