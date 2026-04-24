"""
Endpoint principal: recibe imagen + metadata y lanza el pipeline de agentes
"""
from uuid import UUID
from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.db.models import Petroglyph, PipelineTask
from app.core.celery_app import celery_app
import uuid, os

router = APIRouter()


@router.post("/submit")
async def submit_analysis(
    site_id: UUID = Form(...),
    submitted_by: str = Form(...),
    gps_lat: float | None = Form(None),
    gps_lon: float | None = Form(None),
    field_notes: str | None = Form(None),
    image: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
):
    """
    Recibe una fotografía de campo y lanza el pipeline completo de 6 agentes.
    Devuelve el task_id para consultar el estado.
    """
    # Guardar imagen temporalmente
    img_id = str(uuid.uuid4())
    img_path = f"/app/storage/uploads/{img_id}_{image.filename}"
    os.makedirs(os.path.dirname(img_path), exist_ok=True)

    with open(img_path, "wb") as f:
        f.write(await image.read())

    # Crear registro en DB
    petroglyph = Petroglyph(
        site_id=site_id,
        original_image_path=img_path,
        gps_lat=gps_lat,
        gps_lon=gps_lon,
        field_notes=field_notes,
        submitted_by=submitted_by,
    )
    db.add(petroglyph)
    await db.flush()

    task = PipelineTask(petroglyph_id=petroglyph.id, status="pending")
    db.add(task)
    await db.commit()
    await db.refresh(task)

    # Encolar tarea Celery
    celery_task = celery_app.send_task(
        "app.agents.tasks.run_pipeline",
        args=[str(petroglyph.id), str(task.id), img_path],
    )

    # Guardar celery_task_id
    task.celery_task_id = celery_task.id
    await db.commit()

    return {
        "task_id": str(task.id),
        "celery_task_id": celery_task.id,
        "petroglyph_id": str(petroglyph.id),
        "status": "queued",
        "message": "Análisis encolado. Tiempo estimado: < 45 minutos.",
    }


@router.get("/status/{task_id}")
async def get_task_status(task_id: UUID, db: AsyncSession = Depends(get_db)):
    """Consulta el estado del pipeline para un task_id dado."""
    task = await db.get(PipelineTask, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return {
        "task_id": str(task.id),
        "status": task.status,
        "current_agent": task.current_agent,
        "progress_pct": task.progress_pct,
        "error_message": task.error_message,
        "started_at": task.started_at,
        "completed_at": task.completed_at,
    }
