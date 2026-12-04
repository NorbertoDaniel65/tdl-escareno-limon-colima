"""
Verificador determinista de entregables de la Etapa E4 (Demo Day y Reporte Final).
CITRO-DATA LAB COLIMA — Norberto Daniel Escareño Montaño (23460323).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]

ARCHIVOS_REQUERIDOS_E4 = [
    "pipeline/resumen_cierre_e4.py",
    "pipeline/generar_pdf_e4.py",
    "pipeline/generar_presentacion_e4.py",
    "pipeline/generar_video_e4.py",
    "pipeline/verificar_e4.py",
    "data/oro/resumen_cierre_e4.json",
    "docs/reporte-final.pdf",
    "docs/relatoria-final.md",
    "docs/E4/ENTREGA.md",
    "docs/E4/Entrega_E4_Escareno_Norberto.pdf",
    "docs/E4/reporte-inteligencia-cliente.md",
    "docs/E4/reporte-inteligencia-cliente.pdf",
    "docs/E4/modelo-negocio.md",
    "docs/E4/guion_pitch_7min.md",
    "docs/E4/Presentacion_DemoDay_CitroDataLab.html",
    "docs/E4/Presentacion_DemoDay_CitroDataLab.pdf",
    "docs/E4/video_portafolio_2min.mp4",
]


def verificar_e4() -> int:
    faltantes = []
    for rel in ARCHIVOS_REQUERIDOS_E4:
        p = ROOT_DIR / rel
        if not p.exists() or p.stat().st_size == 0:
            faltantes.append(rel)

    if faltantes:
        print(f"[ERROR] Archivos faltantes o vacíos en E4: {faltantes}")
        return 1

    res = json.loads((ROOT_DIR / "data/oro/resumen_cierre_e4.json").read_text(encoding="utf-8"))
    op = res["operacion_acumulada_e0_e4"]
    sello = res["sello_tdl_final"]
    neg = res["modelo_negocio"]

    assert op["horas_operacion_continuas"] >= 336.0
    assert op["ultimos_14_dias_post_aud01"]["disponibilidad_14d_pct"] >= 95.0
    assert sello["completitud_oro_pct"] == 100.0
    assert sello["cobertura_pytest_pct"] >= 60.0
    assert sello["secretos_expuestos"] == 0
    assert sello["hallazgos_criticos_abiertos"] == 0
    assert neg["plan_empacadora_pro_mxn_mes"] > neg["costo_operacion_escalado_mxn_mes"]

    # Verificar encabezados mágicos de PDFs y MP4
    for pdf_rel in ["docs/reporte-final.pdf", "docs/E4/reporte-inteligencia-cliente.pdf", "docs/E4/Presentacion_DemoDay_CitroDataLab.pdf"]:
        cab = (ROOT_DIR / pdf_rel).read_bytes()[:4]
        assert cab == b"%PDF", f"{pdf_rel} no tiene cabecera PDF válida"

    mp4_bytes = (ROOT_DIR / "docs/E4/video_portafolio_2min.mp4").read_bytes()
    assert b"ftyp" in mp4_bytes[:32], "video_portafolio_2min.mp4 no es un contenedor MP4 válido"

    print("=================================================================")
    print(" VERIFICACIÓN DETERMINISTA E4 — CITRO-DATA LAB COLIMA: EXITOSA")
    print("=================================================================")
    print(f" * Archivos obligatorios E4:          {len(ARCHIVOS_REQUERIDOS_E4)}/{len(ARCHIVOS_REQUERIDOS_E4)}")
    print(f" * Operación acumulada E0 -> E4:      {op['horas_operacion_continuas']} h ({op['operaciones_exitosas_bitacora']} ops exitosas)")
    print(f" * Disponibilidad últimos 14 días:    {op['ultimos_14_dias_post_aud01']['disponibilidad_14d_pct']}% ({op['ultimos_14_dias_post_aud01']['operaciones_exitosas']}/{op['ultimos_14_dias_post_aud01']['operaciones_totales']})")
    print(f" * Sello TDL Final:                   {sello['estado']} (0 secretos, 0 críticos abiertos)")
    print(f" * Video portafolio 2 min (Plan B):   {(ROOT_DIR / 'docs/E4/video_portafolio_2min.mp4').stat().st_size:,} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(verificar_e4())
