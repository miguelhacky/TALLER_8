from sqlmodel import Session, delete, select

from app.modelos import Actividad, Pregunta


def listar(sesion: Session) -> list[Actividad]:
    return list(sesion.exec(select(Actividad).order_by(Actividad.orden)).all())


def obtener(sesion: Session, actividad_id: int) -> Actividad | None:
    return sesion.get(Actividad, actividad_id)


def preguntas(sesion: Session, actividad_id: int) -> list[Pregunta]:
    return list(sesion.exec(select(Pregunta).where(Pregunta.actividad_id == actividad_id)).all())


def crear(sesion: Session, titulo: str, descripcion: str, orden: int, datos: list[dict]) -> Actividad:
    actividad = Actividad(titulo=titulo, descripcion=descripcion, orden=orden)
    sesion.add(actividad)
    sesion.flush()
    for dato in datos:
        sesion.add(Pregunta(**dato, actividad_id=actividad.id))
    sesion.commit()
    sesion.refresh(actividad)
    return actividad


def actualizar(sesion: Session, actividad: Actividad, titulo: str, descripcion: str, orden: int, datos: list[dict]) -> Actividad:
    actividad.titulo = titulo
    actividad.descripcion = descripcion
    actividad.orden = orden
    sesion.exec(delete(Pregunta).where(Pregunta.actividad_id == actividad.id))
    for dato in datos:
        sesion.add(Pregunta(**dato, actividad_id=actividad.id))
    sesion.add(actividad)
    sesion.commit()
    sesion.refresh(actividad)
    return actividad


def eliminar(sesion: Session, actividad: Actividad) -> None:
    sesion.exec(delete(Pregunta).where(Pregunta.actividad_id == actividad.id))
    sesion.delete(actividad)
    sesion.commit()
