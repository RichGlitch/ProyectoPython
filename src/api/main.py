"""API principal."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.rutas_ordenes import router as ordenes_router

app = FastAPI(
    title="API de Órdenes - Proyecto Final",
    description="Servicio de gestión de órdenes con Arquitectura Hexagonal",
    version="1.0.0",
)

# Middlewares
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rutas
app.include_router(ordenes_router)


@app.get("/")
async def root():
    """Endpoint raíz."""
    return {
        "mensaje": "Bienvenido a la API de Órdenes",
        "version": "1.0.0",
        "documentacion": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok"}
