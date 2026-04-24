"""
A1 — Image Processor
Aplica corrección de perspectiva, mejora de contraste CLAHE y normalización.
STUB: implementación completa en Sprint 3.
"""
import logging
logger = logging.getLogger(__name__)


async def process_image(state: dict) -> dict:
    """
    Entrada:  state["image_path"] — ruta de la imagen original
    Salida:   state["processed_image_path"] — ruta de la imagen procesada
              state["deterioration_level"] — estimación inicial
    """
    image_path = state.get("image_path", "")
    logger.info(f"[A1] Procesando imagen: {image_path}")

    # TODO: Implementar con OpenCV
    # import cv2
    # img = cv2.imread(image_path)
    # img = correct_perspective(img)
    # img = apply_clahe(img)
    # processed_path = save_processed(img, image_path)

    return {
        **state,
        "processed_image_path": image_path,  # mock: misma imagen por ahora
        "deterioration_level": "medium",      # mock
    }
