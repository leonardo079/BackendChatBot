"""A3 — Iconographic Comparator (stub)"""
import logging
logger = logging.getLogger(__name__)

async def compare_motifs(state: dict) -> dict:
    """Compara motivos detectados con el inventario de imágenes de referencia."""
    logger.info("[A3] Comparando motivos con corpus iconográfico")
    # TODO: EfficientNet-B0 embeddings + pgvector cosine search
    return {**state, "similar_motifs": [], "iconographic_context": "Pendiente de implementación"}
