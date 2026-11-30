import os
from collections.abc import Generator

from sqlmodel import Session, SQLModel, create_engine

from app import modelos  # noqa: F401

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./plataforma.db")
motor = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {},
)


def crear_tablas() -> None:
    SQLModel.metadata.create_all(motor)


def obtener_sesion() -> Generator[Session, None, None]:
    with Session(motor) as sesion:
        yield sesion
