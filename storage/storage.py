"""
Módulo de almacenamiento — Cloudinary
Maneja subida, descarga y eliminación de imágenes del proyecto.
"""
import cloudinary
import cloudinary.uploader
import cloudinary.api
import logging
import os

logger = logging.getLogger(__name__)

# Configuración desde variables de entorno
cloudinary.config(
    cloud_name = os.getenv("CLOUDINARY_CLOUD_NAME"),
    api_key    = os.getenv("CLOUDINARY_API_KEY"),
    api_secret = os.getenv("CLOUDINARY_API_SECRET"),
    secure     = True
)

# Carpetas dentro de Cloudinary
FOLDERS = {
    "original":      "petroglyphs/original",
    "processed":     "petroglyphs/processed",
    "reconstructed": "petroglyphs/reconstructed",
    "records":       "petroglyphs/records",
}


def upload_image(local_path: str, image_type: str = "original", public_id: str = None) -> dict:
    """
    Sube una imagen a Cloudinary.

    Args:
        local_path:  Ruta local del archivo
        image_type:  'original' | 'processed' | 'reconstructed'
        public_id:   ID personalizado (opcional)

    Returns:
        dict con url, public_id, secure_url, width, height, format
    """
    folder = FOLDERS.get(image_type, FOLDERS["original"])
    try:
        result = cloudinary.uploader.upload(
            local_path,
            folder=folder,
            public_id=public_id,
            resource_type="image",
            overwrite=True,
        )
        logger.info(f"[Storage] Imagen subida: {result['secure_url']}")
        return {
            "url":        result["secure_url"],
            "public_id":  result["public_id"],
            "secure_url": result["secure_url"],
            "width":      result.get("width"),
            "height":     result.get("height"),
            "format":     result.get("format"),
        }
    except Exception as e:
        logger.error(f"[Storage] Error subiendo imagen: {e}")
        raise


def upload_pdf(local_path: str, public_id: str = None) -> dict:
    """Sube un PDF de ficha ICANH a Cloudinary."""
    try:
        result = cloudinary.uploader.upload(
            local_path,
            folder=FOLDERS["records"],
            public_id=public_id,
            resource_type="raw",
            overwrite=True,
        )
        logger.info(f"[Storage] PDF subido: {result['secure_url']}")
        return {
            "url":       result["secure_url"],
            "public_id": result["public_id"],
        }
    except Exception as e:
        logger.error(f"[Storage] Error subiendo PDF: {e}")
        raise


def get_url(public_id: str, transformation: dict = None) -> str:
    """
    Genera URL de acceso con transformaciones opcionales.
    Ejemplo: get_url("petroglyphs/original/img1", {"width": 800, "crop": "scale"})
    """
    if transformation:
        return cloudinary.CloudinaryImage(public_id).build_url(**transformation)
    return cloudinary.CloudinaryImage(public_id).build_url()


def delete_image(public_id: str) -> bool:
    """Elimina una imagen de Cloudinary."""
    try:
        result = cloudinary.uploader.destroy(public_id)
        return result.get("result") == "ok"
    except Exception as e:
        logger.error(f"[Storage] Error eliminando imagen: {e}")
        return False