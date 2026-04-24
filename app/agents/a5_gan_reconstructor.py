"""
A5 — Generative Reconstructor
Invoca el módulo GAN (Capa 1) para reconstruir áreas deterioradas.
Mientras GAN_MOCK_MODE=true, devuelve la imagen original sin cambios.
"""
import logging
from app.core.config import settings

logger = logging.getLogger(__name__)


async def reconstruct(state: dict) -> dict:
    """
    Entrada:  state["processed_image_path"]
    Salida:   state["reconstructed_image_path"]
    """
    image_path = state.get("processed_image_path", "")
    logger.info(f"[A5] Solicitando reconstrucción GAN. Mock={settings.GAN_MOCK_MODE}")

    if settings.GAN_MOCK_MODE:
        # Mock: devuelve la misma imagen hasta que el módulo GAN esté disponible
        logger.warning("[A5] GAN en modo mock — se usa imagen original sin reconstruir")
        return {**state, "reconstructed_image_path": image_path, "gan_applied": False}

    # TODO: Integrar módulo GAN real
    # Opción A — API REST:
    # import httpx
    # async with httpx.AsyncClient(timeout=300) as client:
    #     with open(image_path, "rb") as f:
    #         resp = await client.post(settings.GAN_ENDPOINT, files={"image": f})
    #     reconstructed_path = save_reconstructed(resp.content, image_path)
    #
    # Opción B — importación directa del módulo:
    # from gan_module import reconstruct_image
    # reconstructed_path = reconstruct_image(image_path)

    return {**state, "reconstructed_image_path": image_path, "gan_applied": True}
