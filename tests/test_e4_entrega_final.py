"""
Suite de pruebas unitarias e integrales para la Entrega E4 (Demo Day y Reporte Final):
Verifica reporte técnico final PDF, reporte de inteligencia de 2 páginas para el cliente,
presentación Pitch 7 min, guion, modelo de negocio, relatoría final E0->E4, video MP4
de portafolio de 2 minutos y Sello TDL 6/6 actualizado al cierre.

CITRO-DATA LAB COLIMA — Norberto Daniel Escareño Montaño (23460323).
"""

from __future__ import annotations

import json
from pathlib import Path

from pipeline.verificar_e4 import verificar_e4

ROOT_DIR = Path(__file__).resolve().parents[1]
ORO_DIR = ROOT_DIR / "data" / "oro"
DOCS_DIR = ROOT_DIR / "docs"
E4_DIR = DOCS_DIR / "E4"


def test_reporte_tecnico_final_y_reporte_cliente_pdfs() -> None:
    """Verifica que existan ambos PDFs oficiales de E4 con cabecera %PDF válida y tamaño suficiente."""
    rep_tec = DOCS_DIR / "reporte-final.pdf"
    rep_cli = E4_DIR / "reporte-inteligencia-cliente.pdf"
    pres_pdf = E4_DIR / "Presentacion_DemoDay_CitroDataLab.pdf"

    for ruta in (rep_tec, rep_cli, pres_pdf):
        assert ruta.exists(), f"Falta {ruta}"
        assert ruta.stat().st_size > 100_000
        assert ruta.read_bytes()[:4] == b"%PDF"


def test_relatoria_final_e0_e4_completa() -> None:
    """Verifica que docs/relatoria-final.md integre la historia completa E0->E4 y reflexión de las 3 materias."""
    texto = (DOCS_DIR / "relatoria-final.md").read_text(encoding="utf-8")
    for clave in ["E0", "E1", "E2", "E3", "E4", "Ingeniería de Datos", "Análisis Estadístico", "Calidad en los Sistemas de Información", "IA generativa"]:
        assert clave in texto


def test_modelo_negocio_sostenible_con_numeros() -> None:
    """Verifica que el modelo de negocio defina cliente, precio, costo de operación y punto de equilibrio."""
    texto = (E4_DIR / "modelo-negocio.md").read_text(encoding="utf-8")
    res = json.loads((ORO_DIR / "resumen_cierre_e4.json").read_text(encoding="utf-8"))
    neg = res["modelo_negocio"]

    assert "$0" in texto
    assert "$2,500" in texto
    assert "$1,850" in texto
    assert neg["costo_operacion_mvp_usd_mes"] == 0.0
    assert neg["plan_empacadora_pro_mxn_mes"] > neg["costo_operacion_escalado_mxn_mes"]
    assert neg["punto_equilibrio_clientes_pro"] == 1


def test_guion_pitch_7min_y_presentacion_html() -> None:
    """Verifica que el pitch responda las tres preguntas del cliente y tenga guion cronometrado."""
    guion = (E4_DIR / "guion_pitch_7min.md").read_text(encoding="utf-8")
    pres_html = (E4_DIR / "Presentacion_DemoDay_CitroDataLab.html").read_text(encoding="utf-8")

    assert "Pregunta 1" in guion and "Pregunta 2" in guion and "Pregunta 3" in guion
    assert "Plan B" in guion
    assert pres_html.count('<section class="slide') == 10


def test_video_portafolio_2min_mp4_valido() -> None:
    """Verifica que exista el video MP4 de portafolio de 2 minutos (Plan B) con encabezado ftyp."""
    video = E4_DIR / "video_portafolio_2min.mp4"
    assert video.exists()
    assert video.stat().st_size > 200_000
    assert b"ftyp" in video.read_bytes()[:32]


def test_sello_tdl_cierre_e4_vigente() -> None:
    """Verifica que el Sello TDL siga acreditado 6/6 al cierre final E4 (100% disponibilidad 14d)."""
    res = json.loads((ORO_DIR / "resumen_cierre_e4.json").read_text(encoding="utf-8"))
    op = res["operacion_acumulada_e0_e4"]
    sello = res["sello_tdl_final"]

    assert op["horas_operacion_continuas"] >= 500.0
    assert sello["disponibilidad_14d_pct"] >= 95.0
    assert sello["completitud_oro_pct"] == 100.0
    assert sello["secretos_expuestos"] == 0
    assert sello["hallazgos_criticos_abiertos"] == 0


def test_verificador_determinista_e4() -> None:
    """Ejecuta el verificador oficial de la Etapa E4 y comprueba código de salida 0."""
    assert verificar_e4() == 0
