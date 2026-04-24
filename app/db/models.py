"""
Modelos ORM SQLAlchemy — espejo del esquema en init.sql
"""
import uuid
from datetime import datetime
from sqlalchemy import String, Integer, Float, Boolean, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID, JSONB
from pgvector.sqlalchemy import Vector
from app.db.session import Base


class RupestranSite(Base):
    __tablename__ = "rupestrian_site"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    municipality: Mapped[str] = mapped_column(String(120), nullable=False)
    department: Mapped[str | None] = mapped_column(String(120))
    latitude: Mapped[float | None] = mapped_column(Float)
    longitude: Mapped[float | None] = mapped_column(Float)
    altitude_m: Mapped[int | None] = mapped_column(Integer)
    conservation_status: Mapped[str | None] = mapped_column(String(50))
    estimated_age_min_years: Mapped[int | None] = mapped_column(Integer)
    estimated_age_max_years: Mapped[int | None] = mapped_column(Integer)
    culture: Mapped[str | None] = mapped_column(String(120))
    source: Mapped[str | None] = mapped_column(String(255))
    notes: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)

    petroglyphs: Mapped[list["Petroglyph"]] = relationship(back_populates="site")


class Petroglyph(Base):
    __tablename__ = "petroglyph"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    site_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("rupestrian_site.id"), nullable=False)
    original_image_path: Mapped[str | None] = mapped_column(String(500))
    processed_image_path: Mapped[str | None] = mapped_column(String(500))
    reconstructed_image_path: Mapped[str | None] = mapped_column(String(500))
    detected_motifs: Mapped[dict | None] = mapped_column(JSONB)
    motif_count: Mapped[int] = mapped_column(Integer, default=0)
    deterioration_level: Mapped[str | None] = mapped_column(String(20))
    gps_lat: Mapped[float | None] = mapped_column(Float)
    gps_lon: Mapped[float | None] = mapped_column(Float)
    field_notes: Mapped[str | None] = mapped_column(Text)
    submitted_by: Mapped[str | None] = mapped_column(String(120))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)

    site: Mapped["RupestranSite"] = relationship(back_populates="petroglyphs")
    records: Mapped[list["IcanhRecord"]] = relationship(back_populates="petroglyph")


class IcanhRecord(Base):
    __tablename__ = "icanh_record"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    petroglyph_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("petroglyph.id"), nullable=False)
    content_json: Mapped[dict] = mapped_column(JSONB, nullable=False)
    pdf_path: Mapped[str | None] = mapped_column(String(500))
    generation_time_seconds: Mapped[int | None] = mapped_column(Integer)
    autonomous: Mapped[bool] = mapped_column(Boolean, default=True)
    expert_validated: Mapped[bool] = mapped_column(Boolean, default=False)
    expert_notes: Mapped[str | None] = mapped_column(Text)
    validated_by: Mapped[str | None] = mapped_column(String(120))
    validated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)

    petroglyph: Mapped["Petroglyph"] = relationship(back_populates="records")


class DocumentChunk(Base):
    __tablename__ = "document_chunks"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    source_file: Mapped[str] = mapped_column(String(500), nullable=False)
    source_type: Mapped[str | None] = mapped_column(String(50))
    chunk_index: Mapped[int] = mapped_column(Integer, nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    token_count: Mapped[int | None] = mapped_column(Integer)
    embedding: Mapped[list | None] = mapped_column(Vector(768))
    metadata_: Mapped[dict | None] = mapped_column("metadata", JSONB)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)


class ImageEmbedding(Base):
    __tablename__ = "image_embeddings"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    petroglyph_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("petroglyph.id"))
    motif_label: Mapped[str | None] = mapped_column(String(120))
    image_path: Mapped[str] = mapped_column(String(500), nullable=False)
    embedding: Mapped[list | None] = mapped_column(Vector(1280))
    site_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("rupestrian_site.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)


class PipelineTask(Base):
    __tablename__ = "pipeline_task"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    celery_task_id: Mapped[str | None] = mapped_column(String(255), unique=True)
    petroglyph_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("petroglyph.id"))
    status: Mapped[str] = mapped_column(String(30), default="pending")
    current_agent: Mapped[str | None] = mapped_column(String(10))
    progress_pct: Mapped[int] = mapped_column(Integer, default=0)
    error_message: Mapped[str | None] = mapped_column(Text)
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)
