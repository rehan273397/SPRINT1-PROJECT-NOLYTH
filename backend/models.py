from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Boolean
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from .database import Base


class User(Base):

    __tablename__ = "users"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    username = Column(
        String,
        unique=True,
        index=True,
        nullable=False
    )


    hashed_password = Column(
        String,
        nullable=False
    )


    tasks = relationship(
        "Task",
        back_populates="owner",
        cascade="all, delete"
    )


class Task(Base):

    __tablename__ = "tasks"


    id = Column(
        Integer,
        primary_key=True,
        index=True
    )


    title = Column(
        String,
        nullable=False
    )


    description = Column(
        String,
        default=""
    )


    completed = Column(
        Boolean,
        default=False
    )


    owner_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )


    owner = relationship(
        "User",
        back_populates="tasks"
    )