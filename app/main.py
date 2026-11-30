from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlmodel import Session

from app.datos_iniciales import cargar_datos_iniciales
from app.db import crear_tablas, motor
from app.rutas.actividades import router as actividades_router


@asynccontextmanager
async def lifespan(_app: FastAPI):
    crear_tablas()
    with Session(motor) as sesion:
        cargar_datos_iniciales(sesion)
    yield


app = FastAPI(title="Plataforma Lúdica", lifespan=lifespan)
app.include_router(actividades_router)
