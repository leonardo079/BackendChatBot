"""
Tarea Celery principal: orquesta el pipeline de 6 agentes vía LangGraph.
Por ahora, cada agente es un stub que será implementado en su propio módulo.
"""
from celery import shared_task
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


@shared_task(name="app.agents.tasks.run_pipeline", bind=True)
def run_pipeline(self, petroglyph_id: str, task_id: str, image_path: str):
    """
    Pipeline completo: A1 → A2 → (A3 | A5) → A4 → A6
    """
    from app.db.session import AsyncSessionLocal
    from app.db.models import PipelineTask, Petroglyph, IcanhRecord
    import asyncio

    async def _run():
        async with AsyncSessionLocal() as db:
            task = await db.get(PipelineTask, __import__("uuid").UUID(task_id))
            task.status = "processing"
            task.started_at = datetime.utcnow()
            await db.commit()

            try:
                state = {"petroglyph_id": petroglyph_id, "image_path": image_path}

                # ── A1: Image Processor ─────────────────────────────────
                task.current_agent = "A1"
                task.progress_pct = 10
                await db.commit()
                from app.agents.a1_image_processor import process_image
                state = await process_image(state)
                logger.info(f"[A1] completado: {state.get('processed_image_path')}")

                # ── A2: Motif Detector ──────────────────────────────────
                task.current_agent = "A2"
                task.progress_pct = 25
                await db.commit()
                from app.agents.a2_motif_detector import detect_motifs
                state = await detect_motifs(state)
                logger.info(f"[A2] motivos detectados: {state.get('motif_count', 0)}")

                # ── Bifurcación: A3 o A5 según deterioro ───────────────
                if state.get("needs_reconstruction", False):
                    task.current_agent = "A5"
                    task.progress_pct = 40
                    await db.commit()
                    from app.agents.a5_gan_reconstructor import reconstruct
                    state = await reconstruct(state)
                    logger.info("[A5] reconstrucción GAN completada (mock)")

                task.current_agent = "A3"
                task.progress_pct = 55
                await db.commit()
                from app.agents.a3_iconographic_comparator import compare_motifs
                state = await compare_motifs(state)
                logger.info(f"[A3] comparación iconográfica: {state.get('similar_motifs', [])}")

                # ── A4: Cultural Analyst (RAG) ──────────────────────────
                task.current_agent = "A4"
                task.progress_pct = 70
                await db.commit()
                from app.agents.a4_cultural_analyst import analyze_culture
                state = await analyze_culture(state)
                logger.info("[A4] interpretación cultural generada")

                # ── A6: Documenter ──────────────────────────────────────
                task.current_agent = "A6"
                task.progress_pct = 85
                await db.commit()
                from app.agents.a6_documenter import generate_record
                state = await generate_record(state)
                logger.info(f"[A6] ficha generada: {state.get('pdf_path')}")

                # ── Actualizar DB ───────────────────────────────────────
                petroglyph = await db.get(Petroglyph, __import__("uuid").UUID(petroglyph_id))
                petroglyph.processed_image_path = state.get("processed_image_path")
                petroglyph.reconstructed_image_path = state.get("reconstructed_image_path")
                petroglyph.detected_motifs = state.get("detected_motifs")
                petroglyph.motif_count = state.get("motif_count", 0)
                petroglyph.deterioration_level = state.get("deterioration_level", "none")

                record = IcanhRecord(
                    petroglyph_id=petroglyph.id,
                    content_json=state.get("record_json", {}),
                    pdf_path=state.get("pdf_path"),
                    generation_time_seconds=int((datetime.utcnow() - task.started_at).total_seconds()),
                    autonomous=True,
                )
                db.add(record)

                task.status = "completed"
                task.progress_pct = 100
                task.completed_at = datetime.utcnow()
                await db.commit()

                return {"status": "completed", "record_id": str(record.id)}

            except Exception as e:
                task.status = "failed"
                task.error_message = str(e)
                task.completed_at = datetime.utcnow()
                await db.commit()
                logger.error(f"Pipeline fallido: {e}", exc_info=True)
                raise

    return asyncio.get_event_loop().run_until_complete(_run())
