# Especificación del MVP — Música con Estrellas

## Alcance

El MVP permite a un docente gestionar preguntas del curso Música y a los niños resolver actividades de opción múltiple, registrando intentos y estrellas.

## Historias de usuario y criterios de aceptación

### H1. Gestión docente

Como docente, quiero crear, consultar, actualizar y eliminar actividades, para administrar el curso.

- Dado que envío una actividad con al menos 5 preguntas válidas, cuando la creo, entonces la API responde 201 y devuelve su id y los ids de sus preguntas.
- Dado que existe una actividad, cuando la consulto, actualizo o elimino por id, entonces la API responde 200, 200 o 204 respectivamente.

### H2. Contenido inicial

Como docente, quiero que la plataforma cargue contenido inicial, para iniciar el curso sin registrar cada dato manualmente.

- Dado que la base está vacía, cuando inicia la aplicación, entonces se crea 1 clase, 3 niños y 3 actividades de 5 preguntas.
- Dado que ya existe una clase, cuando inicia la aplicación otra vez, entonces no se duplica ningún dato.

### H3. Entrada del niño

Como niño, quiero entrar con el código de mi clase, mi alias y un avatar, para identificar mi participación.

- Dado que conozco un código de 6 caracteres, cuando lo envío, entonces la plataforma identifica la clase correspondiente.
- Dado que la clase tiene niños registrados y existen 6 avatares disponibles, cuando elijo alias y avatar, entonces ambos se guardan en mi entrada.

### H4. Resolución inmediata

Como niño, quiero responder preguntas y saber de inmediato si acerté, para aprender durante la actividad.

- Dado que una pregunta tiene 3 o 4 opciones, cuando elijo una opción, entonces la plataforma indica si coincide con la respuesta correcta.
- Dado que termino todas las preguntas, cuando se registra el intento, entonces se guardan aciertos, total, duración y fecha.

### H5. Mecánica Estrellas

Como niño, quiero ganar estrellas según mis aciertos, para saber qué tan bien resolví la actividad.

- Dado que acierto 5 de 5 preguntas, cuando termino la actividad, entonces gano 3 estrellas.
- Dado que acierto 4 de 5 preguntas, cuando termino la actividad, entonces gano 2 estrellas.
- Dado que acierto 3 de 5 preguntas, cuando termino la actividad, entonces gano 1 estrella.
- Dado que repito una actividad, cuando obtengo un resultado menor, entonces se conserva el mejor resultado anterior.

### H6. Progreso

Como docente, quiero consultar el progreso de cada niño, para acompañar su aprendizaje.

- Dado que un niño tiene intentos registrados, cuando consulto su progreso, entonces veo el total de aciertos y el porcentaje por actividad.
- Dado que existen varios intentos, cuando consulto las métricas, entonces el tiempo de juego es la suma de sus duraciones y las actividades completadas no se repiten.

## Fuera de alcance

Quedan fuera del MVP las actividades de arrastrar elementos, tocar un mapa, memoria de parejas, misiones, insignias, rachas, niveles, autenticación real y notificaciones.

## Dudas abiertas

| Duda | Supuesto |
|---|---|
| ¿Puede el docente editar una actividad publicada? | Sí, el docente puede actualizarla mediante la API. |
| ¿Se requiere una cuenta real? | No, el acceso usa datos ficticios de la clase. |
