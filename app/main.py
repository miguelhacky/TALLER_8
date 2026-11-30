from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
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


@app.get("/", response_class=HTMLResponse)
def inicio() -> str:
    return """<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Plataforma lúdica de Miguel</title><style>
:root{font-family:Inter,system-ui,sans-serif;color:#172033;background:#f4f7fb}body{margin:0;min-height:100vh;display:grid;place-items:center}.card{width:min(720px,calc(100% - 40px));background:white;border:1px solid #dce5f0;border-radius:24px;padding:42px;box-shadow:0 18px 45px #203b5b18}.star{font-size:42px;color:#e6a400}.eyebrow{color:#52709b;font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:12px}h1{font-size:clamp(30px,6vw,54px);line-height:1.05;margin:10px 0 12px;color:#173b68}p{color:#63738a;font-size:17px}.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:#dce5f0;border:1px solid #dce5f0;border-radius:14px;overflow:hidden;margin:28px 0}.facts div{background:#f8fbff;padding:18px}.facts b{display:block;color:#61728b;font-size:12px;text-transform:uppercase;margin-bottom:7px}.facts span{font-weight:700}.links{display:flex;gap:12px;flex-wrap:wrap}.links a{color:white;background:#1e5c9e;padding:12px 17px;border-radius:10px;text-decoration:none;font-weight:700}.links a.secondary{color:#1e5c9e;background:#e8f1fb}.version{margin-top:24px;font-size:13px;color:#8a98aa}@media(max-width:560px){.card{padding:28px}.facts{grid-template-columns:1fr}}
</style></head><body><main class="card"><div class="star">★</div><div class="eyebrow">Proyecto TALLER_8</div><h1>Plataforma lúdica de Miguel</h1><p>Curso interactivo de Música con actividades, preguntas y recompensas para aprender jugando.</p><section class="facts"><div><b>Aprendiz</b><span>Miguel</span></div><div><b>Curso</b><span>Música</span></div><div><b>Mecánica</b><span>Estrellas</span></div></section><nav class="links"><a href="/docs">Documentación de la API</a><a class="secondary" href="/salud">Estado del servicio</a></nav><div class="version">Versión 1.0 · Desplegado en Render</div></main></body></html>"""


@app.get("/salud")
def salud() -> dict[str, str]:
    return {"estado": "ok", "proyecto": "TALLER_8", "aprendiz": "Miguel"}
