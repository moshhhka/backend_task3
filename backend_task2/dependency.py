from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from core.exceptions import InvalidCredentials
from core.database import get_db
from core.security import decode_access_token
from models.user import User
from repositories import UserRepository

security = HTTPBearer(auto_error=False)


def get_current_user(
    request: Request,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    repository: UserRepository = Depends(UserRepository),
) -> User:
    token = request.cookies.get("access_token")
    if not token and credentials:
        token = credentials.credentials

    if not token:
        raise InvalidCredentials()

    payload = decode_access_token(token)
    if not payload:
        raise InvalidCredentials()

    user_id = payload.get("sub")
    if user_id is None:
        raise InvalidCredentials()

    user = repository.get_by_id(int(user_id))
    if not user:
        raise InvalidCredentials()

    return user
