from fastapi import FastAPI, Depends
from contextlib import asynccontextmanager
from routers.ordenes import router as router_ordenes
from routers.mecanicos import router as router_mecanicos
from routers.repuestos import router as router_repuestos
from routers.facturas import router as router_facturas
from core.config import settings
from models.orden import Orden
from models.repuesto import Repuesto
from models.mecanico import Mecanico
from models.orden_repuesto import OrdenRepuesto
from models.factura import Factura
from core.database import engine, Base
from routers.auth import router as router_auth

# Lifespan: código que se ejecuta antes de que FastAPI arranque
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Base de datos lista.")
    yield
    print("Apagando el servidor y limpiando recursos.")

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Sistema de triaje y facturación",
    version="1.0",
    lifespan=lifespan
)

app.include_router(router_mecanicos)
app.include_router(router_ordenes)
app.include_router(router_repuestos)
app.include_router(router_facturas)
app.include_router(router_auth)

@app.get("/")
async def ping():
    return {"mensaje": f"Bienvenido a {settings.PROJECT_NAME}", "db_configurada": True}