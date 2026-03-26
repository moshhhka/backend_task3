from fastapi import Depends

from core.exceptions import InvalidCredentials, UserAlreadyExists
from core.security import create_access_token, hash_password, verify_password
from repositories import UserRepository
from schemas.users import AccessTokenSchema, UserLoginSchema, UserRegistrationSchema


class UserService:
    def __init__(self, repository: UserRepository = Depends()):
        self.repo = repository

    def create_user(self, user: UserRegistrationSchema) -> AccessTokenSchema:
        existing_user = self.repo.get_by_email(user.email)
        if existing_user:
            raise UserAlreadyExists(user.email)

        db_user = self.repo.create(
            email=user.email,
            hashed_password=hash_password(user.password),
        )
        token = create_access_token({"sub": str(db_user.id)})
        return AccessTokenSchema(access_token=token, token_type="bearer")

    def authenticate_user(self, credentials: UserLoginSchema) -> AccessTokenSchema:
        db_user = self.repo.get_by_email(credentials.email)
        if not db_user or not verify_password(credentials.password, db_user.hashed_password):
            raise InvalidCredentials()

        token = create_access_token({"sub": str(db_user.id)})
        return AccessTokenSchema(access_token=token, token_type="bearer")
