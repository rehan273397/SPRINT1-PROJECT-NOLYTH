from pydantic import BaseModel


class UserCreate(BaseModel):

    username: str

    password: str


class UserResponse(BaseModel):

    id: int

    username: str


class LoginRequest(BaseModel):

    username: str

    password: str


class TaskCreate(BaseModel):

    title: str

    description: str = ""


class TaskUpdate(BaseModel):

    title: str

    description: str

    completed: bool


class TaskResponse(BaseModel):

    id: int

    title: str

    description: str

    completed: bool

    owner_id: int

    class Config:

        from_attributes = True