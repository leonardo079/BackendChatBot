"""
CRUD de sitios rupestres
"""
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.db.models import RupestranSite
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

router = APIRouter()


class SiteOut(BaseModel):
    id: UUID
    name: str
    municipality: str
    department: Optional[str]
    latitude: Optional[float]
    longitude: Optional[float]
    conservation_status: Optional[str]
    culture: Optional[str]
    source: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


class SiteCreate(BaseModel):
    name: str
    municipality: str
    department: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    altitude_m: Optional[int] = None
    conservation_status: Optional[str] = None
    culture: Optional[str] = None
    source: Optional[str] = None
    notes: Optional[str] = None


@router.get("/", response_model=list[SiteOut])
async def list_sites(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(RupestranSite).order_by(RupestranSite.name))
    return result.scalars().all()


@router.get("/{site_id}", response_model=SiteOut)
async def get_site(site_id: UUID, db: AsyncSession = Depends(get_db)):
    site = await db.get(RupestranSite, site_id)
    if not site:
        raise HTTPException(status_code=404, detail="Sitio no encontrado")
    return site


@router.post("/", response_model=SiteOut, status_code=201)
async def create_site(data: SiteCreate, db: AsyncSession = Depends(get_db)):
    site = RupestranSite(**data.model_dump())
    db.add(site)
    await db.commit()
    await db.refresh(site)
    return site
