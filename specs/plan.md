# Plan técnico

## Modelo de datos

```mermaid
erDiagram
    CLASE ||--o{ NINO : contiene
    ACTIVIDAD ||--o{ PREGUNTA : incluye
    NINO ||--o{ INTENTO : realiza
    ACTIVIDAD ||--o{ INTENTO : recibe
    CLASE { int id PK; string nombre; string codigo UK }
    NINO { int id PK; string alias; string avatar; int clase_id FK }
    ACTIVIDAD { int id PK; string titulo; string descripcion; int orden }
    PREGUNTA { int id PK; string enunciado; json opciones; string respuesta_correcta; int actividad_id FK }
    INTENTO { int id PK; int nino_id FK; int actividad_id FK; int aciertos; int total; int duracion_segundos; datetime fecha }
```

## Capas

- `app/modelos/`: tablas SQLModel.
- `app/db.py`: motor, creación de tablas y sesión por petición.
- `app/servicios/actividades.py`: CRUD de actividades y preguntas.
- `app/rutas/actividades.py`: validación Pydantic y endpoints REST.
- `app/datos_iniciales.py`: carga idempotente del curso.
