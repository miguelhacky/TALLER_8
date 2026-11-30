from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Nino, Pregunta

CONTENIDO = [
    ("Instrumentos musicales", "Reconoce instrumentos y sus familias.", [
        ("¿Qué instrumento tiene teclas blancas y negras?", ["Piano", "Tambor", "Flauta"], "Piano"),
        ("¿Cuál instrumento se toca soplando?", ["Flauta", "Guitarra", "Maracas"], "Flauta"),
        ("¿Qué instrumento tiene seis cuerdas?", ["Guitarra", "Piano", "Tambor"], "Guitarra"),
        ("¿Cuál instrumento se golpea para producir sonido?", ["Tambor", "Flauta", "Arpa"], "Tambor"),
        ("¿Qué instrumento tiene cuerdas y se toca con arco?", ["Violín", "Trompeta", "Batería"], "Violín"),
    ]),
    ("Ritmo y pulso", "Explora el pulso, el ritmo y la duración.", [
        ("¿Qué marca el pulso de una canción?", ["Latido constante", "El silencio", "El título"], "Latido constante"),
        ("¿Qué sonido dura más?", ["Una nota larga", "Una palmada", "Un chasquido"], "Una nota larga"),
        ("¿Con qué podemos seguir un ritmo?", ["Palmadas", "Dormir", "Leer"], "Palmadas"),
        ("¿Qué puede ser rápido?", ["El tempo", "El color", "El dibujo"], "El tempo"),
        ("¿Qué usamos para contar pulsos?", ["Números", "Colores", "Letras al azar"], "Números"),
    ]),
    ("Cuidado de la voz y el oído", "Aprende hábitos seguros para disfrutar la música.", [
        ("¿Qué debemos hacer con el volumen?", ["Mantenerlo seguro", "Subirlo al máximo", "No importa"], "Mantenerlo seguro"),
        ("¿Qué ayuda a cuidar la voz?", ["Tomar agua", "Gritar mucho", "No descansar"], "Tomar agua"),
        ("¿Dónde escuchamos los sonidos?", ["En los oídos", "En las manos", "En los zapatos"], "En los oídos"),
        ("¿Qué hacemos después de cantar mucho?", ["Descansar la voz", "Gritar más", "Comer papel"], "Descansar la voz"),
        ("¿Qué debemos evitar cerca del oído?", ["Sonidos muy fuertes", "Música suave", "Una conversación"], "Sonidos muy fuertes"),
    ]),
]


def cargar_datos_iniciales(sesion: Session) -> None:
    if sesion.exec(select(Clase)).first() is not None:
        return
    clase = Clase(nombre="Música 1", codigo="MUSICA")
    sesion.add(clase)
    sesion.flush()
    for alias, avatar in [("colibri", "colibri"), ("tortuga", "tortuga"), ("delfin", "delfin")]:
        sesion.add(Nino(alias=alias, avatar=avatar, clase_id=clase.id))
    for orden, (titulo, descripcion, preguntas) in enumerate(CONTENIDO, start=1):
        actividad = Actividad(titulo=titulo, descripcion=descripcion, orden=orden)
        sesion.add(actividad)
        sesion.flush()
        for enunciado, opciones, correcta in preguntas:
            sesion.add(Pregunta(enunciado=enunciado, opciones=opciones, respuesta_correcta=correcta, actividad_id=actividad.id))
    sesion.commit()
