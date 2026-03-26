from fastapi import APIRouter, Depends, Response, status

from schemas.users import AccessTokenSchema, UserLoginSchema, UserRegistrationSchema
from services.user import UserService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=AccessTokenSchema)
def register_user(user: UserRegistrationSchema, service: UserService = Depends()) -> AccessTokenSchema:
    return service.create_user(user)


@router.post("/login", status_code=status.HTTP_200_OK, response_model=AccessTokenSchema)
def login_user(
    credentials: UserLoginSchema,
    response: Response,
    service: UserService = Depends(),
) -> AccessTokenSchema:
    token = service.authenticate_user(credentials)
    response.set_cookie(key="access_token", value=token.access_token, httponly=True)
    return token
