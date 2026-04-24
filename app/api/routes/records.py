"""Consulta de fichas ICANH generadas"""
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.db.models import IcanhRecord
import os

router = APIRouter()


@router.get("/{record_id}")
async def get_record(record_id: UUID, db: AsyncSession = Depends(get_db)):
    record = await db.get(IcanhRecord, record_id)
    if not record:
        raise HTTPException(status_code=404, detail="Ficha no encontrada")
    return record.content_json


@router.get("/{record_id}/pdf")
async def download_pdf(record_id: UUID, db: AsyncSession = Depends(get_db)):
    record = await db.get(IcanhRecord, record_id)
    if not record or not record.pdf_path:
        raise HTTPException(status_code=404, detail="PDF no disponible")
    if not os.path.exists(record.pdf_path):
        raise HTTPException(status_code=404, detail="Archivo PDF no encontrado en disco")
    return FileResponse(record.pdf_path, media_type="application/pdf", filename=f"ficha_{record_id}.pdf")
