from fastapi import Depends

from core.exceptions import TaskNotFound
from models.user import User
from repositories import CommentRepository, TaskRepository
from schemas.comment import CommentCreate


class CommentService:
    def __init__(
        self,
        comment_repository: CommentRepository = Depends(),
        task_repository: TaskRepository = Depends(),
    ):
        self.comment_repo = comment_repository
        self.task_repo = task_repository

    def create_comment(self, task_id: int, payload: CommentCreate, user: User):
        task = self.task_repo.get_by_id_for_owner(task_id=task_id, owner_id=user.id)
        if not task:
            raise TaskNotFound(task_id)

        return self.comment_repo.create(content=payload.content, task_id=task.id)

    def get_comments(self, task_id: int, user: User):
        task = self.task_repo.get_by_id_for_owner(task_id=task_id, owner_id=user.id)
        if not task:
            raise TaskNotFound(task_id)

        return self.comment_repo.get_all_by_task(task.id)
