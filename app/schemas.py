from pydantic import BaseModel, EmailStr, Field


class LoginRequest(BaseModel):
    email: EmailStr

    password: str = Field(
        min_length=6,
        max_length=100
    )


class LoginResponse(BaseModel):
    success: bool
    access_token: str | None = None
    token_type: str | None = None
    message: str | None = None