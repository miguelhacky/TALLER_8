from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status
from pydantic import BaseModel, Field, field_validator
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Actividad
from app.servicios import actividades as servicio

router = APIRouter(prefix="/api/actividades", tags=["actividades"])


class PreguntaEntrada(BaseModel):
    enunciado: str
    opciones: list[str] = Field(min_length=3, max_length=4)
    respuesta_correcta: str

    @field_validator("respuesta_correcta")
    @classmethod
    def respuesta_en_opciones(cls, valor: str, info):
        if valor not in info.data.get("opciones", []):
            raise ValueError("La respuesta correcta debe estar entre las opciones")
        return valor


class ActividadEntrada(BaseModel):
    titulo: str = Field(min_length=1)
    descripcion: str = ""
    orden: int
    preguntas: list[PreguntaEntrada] = Field(min_length=5)


def salida(sesion: Session, actividad: Actividad) -> dict:
    return {
        "id": actividad.id,
        "titulo": actividad.titulo,
        "descripcion": actividad.descripcion,
        "orden": actividad.orden,
        "preguntas": [p.model_dump() for p in servicio.preguntas(sesion, actividad.id)],
    }


Sesion = Annotated[Session, Depends(obtener_sesion)]


@router.get("")
def listar(sesion: Sesion):
    return [salida(sesion, actividad) for actividad in servicio.listar(sesion)]


@router.post("", status_code=status.HTTP_201_CREATED)
def crear(datos: ActividadEntrada, sesion: Sesion):
    actividad = servicio.crear(sesion, datos.titulo, datos.descripcion, datos.orden, [p.model_dump() for p in datos.preguntas])
    return salida(sesion, actividad)


@router.get("/{actividad_id}")
def obtener(actividad_id: int, sesion: Sesion):
    actividad = servicio.obtener(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    return salida(sesion, actividad)


@router.put("/{actividad_id}")
def actualizar(actividad_id: int, datos: ActividadEntrada, sesion: Sesion):
    actividad = servicio.obtener(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    resultado = servicio.actualizar(sesion, actividad, datos.titulo, datos.descripcion, datos.orden, [p.model_dump() for p in datos.preguntas])
    return salida(sesion, resultado)


@router.delete("/{actividad_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar(actividad_id: int, sesion: Sesion):
    actividad = servicio.obtener(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=404, detail="Actividad no encontrada")
    servicio.eliminar(sesion, actividad)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
