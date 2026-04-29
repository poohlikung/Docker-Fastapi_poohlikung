from pydantic import BaseModel, Field

class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    description: str | None = None

class UserCreate(UserBase):
    password: str = Field(..., min_length=4)

class UserUpdate(BaseModel):
    username: str | None = None
    password: str | None = None
    description: str | None = None

class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True