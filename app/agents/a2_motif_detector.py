"""
A2 — Motif Detector
Detecta y localiza figuras rupestres usando YOLOv8 fine-tuned.
STUB: implementación completa en Sprint 3 (requiere dataset anotado).
"""
import logging
logger = logging.getLogger(__name__)


async def detect_motifs(state: dict) -> dict:
    """
    Entrada:  state["processed_image_path"]
    Salida:   state["detected_motifs"]  — lista de bounding boxes con label y confianza
              state["motif_count"]
              state["needs_reconstruction"] — True si hay deterioro significativo
    """
    image_path = state.get("processed_image_path", "")
    logger.info(f"[A2] Detectando motivos en: {image_path}")

    # TODO: Implementar con YOLOv8
    # from ultralytics import YOLO
    # model = YOLO("models/petroglyph_yolov8.pt")
    # results = model(image_path, conf=settings.YOLO_CONFIDENCE_THRESHOLD)
    # motifs = parse_results(results)

    # Mock: respuesta simulada
    mock_motifs = [
        {"label": "antropomorfo", "confidence": 0.88, "bbox": [120, 80, 200, 250]},
        {"label": "geométrico",   "confidence": 0.75, "bbox": [310, 150, 100, 90]},
    ]
    deterioration = state.get("deterioration_level", "none")
    needs_reconstruction = deterioration in ("high", "severe")

    return {
        **state,
        "detected_motifs": mock_motifs,
        "motif_count": len(mock_motifs),
        "needs_reconstruction": needs_reconstruction,
    }
