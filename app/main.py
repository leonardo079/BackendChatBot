"""
Petroglyph AI Platform — FastAPI Application Entry Point
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db.session import init_db
from app.api.routes import analysis, sites, records, health


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Inicialización y limpieza al arrancar/apagar el servidor."""
    await init_db()
    yield


app = FastAPI(
    title="Petroglyph AI Platform",
    description="Sistema IA para reconstrucción y análisis de petroglifos andinos colombianos",
    version="0.1.0",
    lifespan=lifespan,
)

# ─── CORS ─────────────────────────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Routers ──────────────────────────────────────────────────────────────
app.include_router(health.router,    prefix="/api/v1",         tags=["health"])
app.include_router(sites.router,     prefix="/api/v1/sites",   tags=["sites"])
app.include_router(analysis.router,  prefix="/api/v1/analysis",tags=["analysis"])
app.include_router(records.router,   prefix="/api/v1/records", tags=["records"])
