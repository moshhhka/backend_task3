from pydantic import BaseModel, EmailStr


class UserRegistrationSchema(BaseModel):
    email: EmailStr
    password: str


class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str


class UserInfoSchema(BaseModel):
    id: int
    email: EmailStr

    class Config:
        from_attributes = True


class AccessTokenSchema(BaseModel):
    access_token: str
    token_type: str = "bearer"
