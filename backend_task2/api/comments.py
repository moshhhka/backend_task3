from fastapi import APIRouter, Depends

from dependency import get_current_user
from models.user import User
from schemas.comment import CommentCreate, CommentOut
from services.comment_service import CommentService

router = APIRouter(prefix="/v1/tasks", tags=["comments"])


@router.post("/{task_id}/comments", response_model=CommentOut)
def create_comment(
    task_id: int,
    comment: CommentCreate,
    current_user: User = Depends(get_current_user),
    service: CommentService = Depends(),
):
    return service.create_comment(task_id, comment, current_user)


@router.get("/{task_id}/comments", response_model=list[CommentOut])
def get_comments(
    task_id: int,
    current_user: User = Depends(get_current_user),
    service: CommentService = Depends(),
):
    return service.get_comments(task_id, current_user)
