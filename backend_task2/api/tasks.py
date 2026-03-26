from fastapi import APIRouter, Depends

from dependency import get_current_user
from models.user import User
from schemas.task import TaskCreate, TaskOut, TaskUpdate
from services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("", response_model=TaskOut)
def create_task(
    task: TaskCreate,
    current_user: User = Depends(get_current_user),
    service: TaskService = Depends(),
):
    return service.create_task(task, current_user)


@router.get("", response_model=list[TaskOut])
def get_tasks(
    current_user: User = Depends(get_current_user),
    service: TaskService = Depends(),
):
    return service.get_tasks(current_user)


@router.get("/{task_id}", response_model=TaskOut)
def get_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    service: TaskService = Depends(),
):
    return service.get_task(task_id, current_user)


@router.put("/{task_id}", response_model=TaskOut)
def update_task(
    task_id: int,
    task_update: TaskUpdate,
    current_user: User = Depends(get_current_user),
    service: TaskService = Depends(),
):
    return service.update_task(task_id, task_update, current_user)


@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    service: TaskService = Depends(),
):
    service.delete_task(task_id, current_user)
    return {"message": "Task deleted"}
