from enum import Enum
from typing import Any

from fastapi import HTTPException


class ErrorCode(Enum):
    TASK_NOT_FOUND = "TASK_NOT_FOUND"
    COMMENT_NOT_FOUND = "COMMENT_NOT_FOUND"
    USER_NOT_FOUND = "USER_NOT_FOUND"
    USER_ALREADY_EXISTS = "USER_ALREADY_EXISTS"
    INVALID_CREDENTIALS = "INVALID_CREDENTIALS"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    INTERNAL_SERVER_ERROR = "INTERNAL_SERVER_ERROR"


class AppException(HTTPException):
    def __init__(
        self,
        status_code: int,
        error_code: ErrorCode,
        message: str,
        field: str | None = None,
        details: dict[str, Any] | None = None,
    ):
        super().__init__(
            status_code=status_code,
            detail={
                "code": error_code.value,
                "message": message,
                "field": field,
                "details": details or {},
            },
        )


class TaskNotFound(AppException):
    def __init__(self, task_id: int):
        super().__init__(
            status_code=404,
            error_code=ErrorCode.TASK_NOT_FOUND,
            message=f"Task with id {task_id} not found",
            details={"task_id": task_id},
        )


class CommentNotFound(AppException):
    def __init__(self, comment_id: int):
        super().__init__(
            status_code=404,
            error_code=ErrorCode.COMMENT_NOT_FOUND,
            message=f"Comment with id {comment_id} not found",
            details={"comment_id": comment_id},
        )


class UserNotFound(AppException):
    def __init__(self, user_id: int):
        super().__init__(
            status_code=404,
            error_code=ErrorCode.USER_NOT_FOUND,
            message=f"User with id {user_id} not found",
            details={"user_id": user_id},
        )


class UserAlreadyExists(AppException):
    def __init__(self, email: str):
        super().__init__(
            status_code=400,
            error_code=ErrorCode.USER_ALREADY_EXISTS,
            message="User already exists",
            field="email",
            details={"email": email},
        )


class InvalidCredentials(AppException):
    def __init__(self):
        super().__init__(
            status_code=401,
            error_code=ErrorCode.INVALID_CREDENTIALS,
            message="Could not validate credentials",
        )
