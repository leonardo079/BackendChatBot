"""
A6 — Documenter
Consolida todos los resultados del pipeline y genera la ficha ICANH
en formato JSON y PDF usando Jinja2 + WeasyPrint.
"""
import os
import uuid
import json
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

ICANH_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<style>
  body { font-family: Georgia, serif; margin: 40px; color: #1a1a1a; font-size: 13px; }
  h1 { font-size: 18px; text-align: center; border-bottom: 2px solid #333; padding-bottom: 8px; }
  h2 { font-size: 14px; background: #e8e4dc; padding: 4px 8px; margin-top: 20px; }
  table { width: 100%; border-collapse: collapse; margin: 8px 0; }
  td, th { border: 1px solid #aaa; padding: 5px 8px; vertical-align: top; }
  th { background: #f0ece4; width: 35%; font-weight: bold; }
  .interpretation { background: #fafaf7; padding: 12px; border-left: 3px solid #8b7355; margin: 8px 0; }
  .footer { margin-top: 40px; font-size: 11px; color: #666; text-align: center; }
  .badge { display:inline-block; background:#8b7355; color:#fff; padding:2px 8px; border-radius:3px; font-size:11px; }
</style>
</head>
<body>
<h1>FICHA DE REGISTRO PATRIMONIO RUPESTRE — ICANH</h1>
<span class="badge">Generada automáticamente por Petroglyph AI</span>

<h2>1. IDENTIFICACIÓN DEL SITIO</h2>
<table>
  <tr><th>ID Petroglifo</th><td>{{ petroglyph_id }}</td></tr>
  <tr><th>Sitio</th><td>{{ site_name }}</td></tr>
  <tr><th>Municipio</th><td>{{ municipality }}</td></tr>
  <tr><th>Coordenadas GPS</th><td>{{ gps_lat }}, {{ gps_lon }}</td></tr>
  <tr><th>Fecha de registro</th><td>{{ fecha_registro }}</td></tr>
  <tr><th>Registrado por</th><td>{{ submitted_by }}</td></tr>
</table>

<h2>2. ANÁLISIS DE MOTIVOS</h2>
<table>
  <tr><th>Cantidad de motivos</th><td>{{ motif_count }}</td></tr>
  <tr><th>Nivel de deterioro</th><td>{{ deterioration_level }}</td></tr>
  <tr><th>Reconstrucción GAN aplicada</th><td>{{ gan_applied }}</td></tr>
</table>

<table>
  <tr><th>Tipo</th><th>Confianza</th><th>Bounding Box</th></tr>
  {% for m in motifs %}
  <tr>
    <td>{{ m.label }}</td>
    <td>{{ "%.0f"|format(m.confidence * 100) }}%</td>
    <td>{{ m.bbox }}</td>
  </tr>
  {% endfor %}
</table>

<h2>3. INTERPRETACIÓN CULTURAL</h2>
<div class="interpretation">{{ cultural_interpretation }}</div>

<h2>4. CONTEXTO ICONOGRÁFICO</h2>
<div class="interpretation">{{ iconographic_context }}</div>

<h2>5. NOTAS DE CAMPO</h2>
<div class="interpretation">{{ field_notes or "Sin notas adicionales." }}</div>

<h2>6. METADATOS TÉCNICOS</h2>
<table>
  <tr><th>Tiempo de generación</th><td>{{ generation_time }}s</td></tr>
  <tr><th>Versión del sistema</th><td>Petroglyph AI v0.1.0</td></tr>
  <tr><th>Estado validación experto</th><td>Pendiente</td></tr>
</table>

<div class="footer">
  Documento generado automáticamente — Requiere validación por arqueólogo certificado ICANH<br>
  Universidad Pedagógica y Tecnológica de Colombia (UPTC) · {{ fecha_registro }}
</div>
</body>
</html>
"""


async def generate_record(state: dict) -> dict:
    """
    Consolida el estado del pipeline y genera ficha ICANH en JSON y PDF.
    """
    logger.info("[A6] Generando ficha ICANH")

    record_json = {
        "petroglyph_id": state.get("petroglyph_id"),
        "site_name": state.get("site_name", "Desconocido"),
        "municipality": state.get("municipality", "Desconocido"),
        "gps_lat": state.get("gps_lat"),
        "gps_lon": state.get("gps_lon"),
        "submitted_by": state.get("submitted_by", "Desconocido"),
        "fecha_registro": datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
        "motif_count": state.get("motif_count", 0),
        "detected_motifs": state.get("detected_motifs", []),
        "deterioration_level": state.get("deterioration_level", "unknown"),
        "gan_applied": state.get("gan_applied", False),
        "cultural_interpretation": state.get("cultural_interpretation", ""),
        "iconographic_context": state.get("iconographic_context", ""),
        "field_notes": state.get("field_notes"),
        "original_image": state.get("original_image_path"),
        "processed_image": state.get("processed_image_path"),
        "reconstructed_image": state.get("reconstructed_image_path"),
    }

    # Generar PDF con Jinja2 + WeasyPrint
    pdf_path = None
    try:
        from jinja2 import Template
        from weasyprint import HTML

        template = Template(ICANH_TEMPLATE)
        html_content = template.render(
            **record_json,
            motifs=record_json["detected_motifs"],
            generation_time=state.get("generation_time_seconds", "N/A"),
        )

        output_dir = "/app/storage/records"
        os.makedirs(output_dir, exist_ok=True)
        pdf_path = f"{output_dir}/{state.get('petroglyph_id', uuid.uuid4())}.pdf"
        HTML(string=html_content).write_pdf(pdf_path)
        logger.info(f"[A6] PDF generado: {pdf_path}")

    except Exception as e:
        logger.error(f"[A6] Error generando PDF: {e}")

    return {
        **state,
        "record_json": record_json,
        "pdf_path": pdf_path,
    }
