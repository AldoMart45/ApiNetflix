from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from infrastructure.adapters.contenido_memory import ContenidoMemoryRepository
from application.services.contenido_service import ContenidoService

app = FastAPI(
    title="Netflix - Microservicio A",
    description="Catálogo y Reproducción",
    version="1.0"
)

repo = ContenidoMemoryRepository()
service = ContenidoService(repo)

class ContenidoRequest(BaseModel):
    id: int
    catalogo: str
    perfil: str
    idioma: str
    calidad: str

class ContenidoUpdate(BaseModel):
    catalogo: str
    perfil: str
    idioma: str
    calidad: str

@app.post("/contenido", tags=["Contenido"])
def crear_contenido(contenido: ContenidoRequest):
    nuevo = service.crear_contenido(
        contenido.id,
        contenido.catalogo,
        contenido.perfil,
        contenido.idioma,
        contenido.calidad
    )
    return {
        "mensaje": "Contenido registrado",
        "contenido": nuevo.__dict__
    }

@app.get("/contenido", tags=["Contenido"])
def listar_contenido():
    contenidos = service.listar_contenido()
    return [c.__dict__ for c in contenidos]

@app.get("/contenido/{id}", tags=["Contenido"])
def obtener_contenido(id: int):
    contenido = service.obtener_contenido(id)
    if not contenido:
        raise HTTPException(status_code=404, detail="Contenido no encontrado")
    return contenido.__dict__

@app.put("/contenido/{id}", tags=["Contenido"])
def actualizar_contenido(id: int, datos: ContenidoUpdate):
    actualizado = service.actualizar_contenido(
        id,
        datos.catalogo,
        datos.perfil,
        datos.idioma,
        datos.calidad
    )
    if not actualizado:
        raise HTTPException(status_code=404, detail="Contenido no encontrado")
    return {"mensaje": "Contenido actualizado"}

@app.delete("/contenido/{id}", tags=["Contenido"])
def eliminar_contenido(id: int):
    eliminado = service.eliminar_contenido(id)
    if not eliminado:
        raise HTTPException(status_code=404, detail="Contenido no encontrado")
    return {"mensaje": "Contenido eliminado"}