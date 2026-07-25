# removed unintended import

from fastapi import FastAPI

from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from .database import engine
from .database import Base
from .database import get_db

from .models import User
from .models import Task

from .schemas import UserCreate
from .schemas import UserResponse
from .schemas import LoginRequest

from .schemas import TaskCreate
from .schemas import TaskUpdate
from .schemas import TaskResponse

from .auth import hash_password
from .auth import verify_password
from .auth import create_access_token
from .auth import get_current_user


Base.metadata.create_all(
    bind=engine
)


app = FastAPI(
    title="Task Manager API"
)


@app.get("/")
def home():
    return {"message": "Task Manager API is running"}


@app.post("/register")
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.username == user.username
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    hashed_password = hash_password(
        user.password
    )

    new_user = User(
        username=user.username,
        hashed_password=hashed_password
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message": "Account created successfully"
    }



@app.post("/login")
def login(

    user: LoginRequest,

    db: Session = Depends(get_db)

):

    existing_user = db.query(User).filter(

        User.username == user.username

    ).first()


    if not existing_user:

        raise HTTPException(

            status_code=401,

            detail="Invalid username or password"

        )


    password_correct = verify_password(

        user.password,

        existing_user.hashed_password

    )


    if not password_correct:

        raise HTTPException(

            status_code=401,

            detail="Invalid username or password"

        )


    token = create_access_token(

        existing_user.username

    )


    return {

        "access_token": token,

        "token_type": "bearer"

    }


@app.post(
    "/tasks",
    response_model=TaskResponse
)
def create_task(

    task: TaskCreate,

    db: Session = Depends(get_db),

    current_user: User = Depends(
        get_current_user
    )

):

    new_task = Task(

        title=task.title,

        description=task.description,

        completed=False,

        owner_id=current_user.id

    )


    db.add(new_task)

    db.commit()

    db.refresh(new_task)


    return new_task


@app.get(
    "/tasks",

    response_model=list[TaskResponse]
)
def get_tasks(

    db: Session = Depends(get_db),

    current_user: User = Depends(
        get_current_user
    )

):

    tasks = db.query(Task).filter(

        Task.owner_id == current_user.id

    ).all()


    return tasks


@app.put(
    "/tasks/{task_id}",

    response_model=TaskResponse
)
def update_task(

    task_id: int,

    updated_task: TaskUpdate,

    db: Session = Depends(get_db),

    current_user: User = Depends(
        get_current_user
    )

):

    task = db.query(Task).filter(

        Task.id == task_id,

        Task.owner_id == current_user.id

    ).first()


    if not task:

        raise HTTPException(

            status_code=404,

            detail="Task not found"

        )


    task.title = updated_task.title

    task.description = updated_task.description

    task.completed = updated_task.completed


    db.commit()

    db.refresh(task)


    return task


@app.delete(
    "/tasks/{task_id}"
)
def delete_task(

    task_id: int,

    db: Session = Depends(get_db),

    current_user: User = Depends(
        get_current_user
    )

):

    task = db.query(Task).filter(

        Task.id == task_id,

        Task.owner_id == current_user.id

    ).first()


    if not task:

        raise HTTPException(

            status_code=404,

            detail="Task not found"

        )


    db.delete(task)

    db.commit()


    return {

        "message": "Task deleted successfully"

    }