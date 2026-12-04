"""
Generador determinista de los reportes PDF oficiales de la Entrega E4:
  1. docs/reporte-final.pdf (Reporte Técnico Final integral E0 -> E4, con copias
     en docs/E4/Entrega_E4_Escareno_Norberto.pdf y scratch/Entrega_E4_Escareno_Norberto.pdf)
  2. docs/E4/reporte-inteligencia-cliente.pdf (Reporte de Inteligencia de 2 páginas para el cliente)

Cumple estrictamente el Molde Oficial TecNM — Instituto Tecnológico de Colima:
  - Logos institucionales (TecNM izquierda, IT Colima derecha) en TODAS las páginas.
  - Tipografía estrictamente Arial negra: Títulos 16 pt negrita, Subtítulos 14 pt negrita, Cuerpo 12 pt.
  - SIN líneas horizontales separadoras (ni bajo los logos, ni bajo títulos, ni <hr>).
  - Compilado vía msedge --headless --disable-gpu --no-pdf-header-footer --print-to-pdf.

Autor: Norberto Daniel Escareño Montaño (23460323)
"""

from __future__ import annotations

import base64
import json
from pathlib import Path
import shutil
import subprocess

import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]
ORO_DIR = ROOT_DIR / "data" / "oro"
PLANTILLA_DIR = ROOT_DIR.parent / "plantilla_tecnm"


def _img_b64(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def _render_html_a_pdf(html: str, html_temp: Path, pdf_out: Path) -> Path:
    html_temp.parent.mkdir(parents=True, exist_ok=True)
    pdf_out.parent.mkdir(parents=True, exist_ok=True)
    html_temp.write_text(html, encoding="utf-8")

    edge_candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    edge_exe = next((p for p in edge_candidates if Path(p).exists()), None)
    if not edge_exe:
        raise FileNotFoundError("No se encontró Microsoft Edge para renderizar el PDF.")

    cmd = [
        edge_exe,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_out.resolve()}",
        html_temp.resolve().as_uri(),
    ]
    subprocess.run(cmd, check=True)
    if html_temp.exists():
        html_temp.unlink()
    return pdf_out


def _css_base_tecnm(compacto_cliente: bool = False) -> str:
    margen = "10mm 14mm 10mm 14mm" if compacto_cliente else "12mm 16mm 14mm 16mm"
    lh = "1.28" if compacto_cliente else "1.38"
    return f"""
  @page {{
    size: letter;
    margin: {margen};
  }}
  body {{
    font-family: Arial, sans-serif;
    font-size: 12pt;
    line-height: {lh};
    color: #000000;
    background: #ffffff;
    margin: 0;
    padding: 0;
  }}
  table.marco-pagina {{
    width: 100%;
    max-width: 100%;
    table-layout: fixed;
    border-collapse: collapse;
  }}
  table.marco-pagina thead {{
    display: table-header-group;
  }}
  .encabezado-institucional {{
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 10px;
    border: none;
  }}
  .encabezado-institucional td {{
    vertical-align: middle;
    padding: 0 0 6px 0;
    border: none;
  }}
  .logo-izq {{
    height: 46px;
    width: auto;
  }}
  .logo-der {{
    height: 50px;
    width: auto;
  }}
  .portada-bloque {{
    text-align: center;
    padding-top: 24px;
    min-height: 204mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .portada-linea-inst {{
    font-family: Arial, sans-serif;
    font-size: 16pt;
    font-weight: 700;
    margin: 4px 0;
  }}
  .portada-depto {{
    font-family: Arial, sans-serif;
    font-size: 14pt;
    font-weight: 700;
    margin: 14px 0 4px 0;
  }}
  .portada-carrera {{
    font-family: Arial, sans-serif;
    font-size: 14pt;
    font-weight: 700;
    margin: 2px 0 22px 0;
  }}
  .portada-campo-etiq {{
    font-family: Arial, sans-serif;
    font-size: 12pt;
    font-weight: 700;
    margin: 15px 0 3px 0;
  }}
  .portada-campo-val {{
    font-family: Arial, sans-serif;
    font-size: 14pt;
    font-weight: 700;
    margin: 2px 0;
  }}
  .portada-sub {{
    font-family: Arial, sans-serif;
    font-size: 12pt;
    font-weight: 400;
    margin: 2px 0;
  }}
  .portada-pie {{
    text-align: right;
    font-family: Arial, sans-serif;
    font-size: 12pt;
    font-weight: 700;
    margin-top: 28px;
  }}
  .salto-pagina {{
    page-break-before: always;
  }}
  h1 {{
    font-family: Arial, sans-serif;
    font-size: 16pt;
    font-weight: 700;
    color: #000000;
    margin: 6px 0 6px 0;
    border: none;
    page-break-after: avoid;
  }}
  h2 {{
    font-family: Arial, sans-serif;
    font-size: 16pt;
    font-weight: 700;
    color: #000000;
    margin: 14px 0 6px 0;
    border: none;
    page-break-after: avoid;
  }}
  h3 {{
    font-family: Arial, sans-serif;
    font-size: 14pt;
    font-weight: 700;
    color: #000000;
    margin: 10px 0 4px 0;
    border: none;
    page-break-after: avoid;
  }}
  p, li {{
    font-family: Arial, sans-serif;
    font-size: 12pt;
    margin: 4px 0 6px 0;
    text-align: justify;
  }}
  ul, ol {{
    margin: 4px 0 8px 0;
    padding-left: 22px;
  }}
  .tabla-datos {{
    width: 100%;
    max-width: 100%;
    border-collapse: collapse;
    font-family: Arial, sans-serif;
    font-size: 9.2pt;
    line-height: 1.25;
    margin: 6px 0 10px 0;
    page-break-inside: avoid;
  }}
  .tabla-datos th {{
    background-color: #f3f4f6;
    color: #000000;
    font-weight: 700;
    text-align: left;
    padding: 4px 6px;
    border: 1px solid #9ca3af;
  }}
  .tabla-datos td {{
    padding: 4px 6px;
    border: 1px solid #d1d5db;
    vertical-align: top;
  }}
  .tabla-datos tr:nth-child(even) {{
    background-color: #fafafa;
  }}
  .cuadro-resumen {{
    border: 1px solid #9ca3af;
    background-color: #f9fafb;
    padding: 8px 11px;
    margin: 8px 0 10px 0;
    font-family: Arial, sans-serif;
    font-size: 12pt;
    page-break-inside: avoid;
  }}
  .figura {{
    width: 100%;
    height: auto;
    margin: 6px 0 10px 0;
    border: 1px solid #d1d5db;
    page-break-inside: avoid;
  }}
  pre.bloque-codigo {{
    font-family: Consolas, 'Courier New', monospace;
    font-size: 9.5pt;
    line-height: 1.32;
    background: #f5f5f5;
    border: 1px solid #d1d5db;
    padding: 8px 10px;
    white-space: pre-wrap;
    margin: 6px 0 10px 0;
    page-break-inside: avoid;
  }}
  code {{
    font-family: Consolas, 'Courier New', monospace;
    font-size: 10.5pt;
    background: #f3f4f6;
    padding: 0 3px;
  }}
"""


def generar_reporte_tecnico_final_pdf() -> Path:
    logo_tecnm = _img_b64(PLANTILLA_DIR / "logo_tecnm.png")
    logo_itc = _img_b64(PLANTILLA_DIR / "logo_itcolima.png")

    fig_e1_pron = _img_b64(ROOT_DIR / "docs" / "E1" / "figuras" / "fig5_pronostico_final_ic95_residuos.png")
    fig_e2_geo = _img_b64(ROOT_DIR / "docs" / "E2" / "figuras" / "fig1_mapa_geoespacial_colima_e2.png")
    fig_e3_pca = _img_b64(ROOT_DIR / "docs" / "E3" / "figuras" / "fig2_pca_sedimentacion_y_biplot_municipios_e3.png")
    fig_e3_opt = _img_b64(ROOT_DIR / "docs" / "E3" / "figuras" / "fig4_optimizacion_pipeline_antes_despues_e3.png")
    fig_e3_sello = _img_b64(ROOT_DIR / "docs" / "E3" / "figuras" / "fig5_retrospectiva_psp_modelos_y_sello_tdl_e3.png")

    res_e4 = json.loads((ORO_DIR / "resumen_cierre_e4.json").read_text(encoding="utf-8"))
    op = res_e4["operacion_acumulada_e0_e4"]
    h1 = res_e4["hallazgos_principales"]["hallazgo_1_pronostico_sarima"]
    h2 = res_e4["hallazgos_principales"]["hallazgo_2_ingenieria_doe_y_optimizacion"]
    h3 = res_e4["hallazgos_principales"]["hallazgo_3_multivariado_pca_manova"]
    psp = res_e4["calidad_y_psp_total_e0_e4"]
    neg = res_e4["modelo_negocio"]

    filas_psp = ""
    for r in psp["por_etapa"]:
        filas_psp += (
            f"<tr><td>{r['etapa']}</td><td>{r['sesiones']}</td><td>{r['horas_netas']:.2f} h</td>"
            f"<td>{r['defectos']}</td><td>{r['eliminados_revision']}</td><td>{r['yield_revision_pct']:.1f}%</td></tr>"
        )

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Reporte Técnico Final E4 - CITRO-DATA LAB COLIMA</title>
<style>{_css_base_tecnm(compacto_cliente=False)}</style>
</head>
<body>
<table class="marco-pagina">
  <thead>
    <tr>
      <td>
        <table class="encabezado-institucional">
          <tr>
            <td style="text-align:left; width:50%;"><img class="logo-izq" src="{logo_tecnm}" alt="TecNM"></td>
            <td style="text-align:right; width:50%;"><img class="logo-der" src="{logo_itc}" alt="IT Colima"></td>
          </tr>
        </table>
      </td>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <div class="portada-bloque">
          <div>
            <div class="portada-linea-inst">TECNOLÓGICO NACIONAL DE MÉXICO</div>
            <div class="portada-linea-inst">INSTITUTO TECNOLÓGICO DE COLIMA</div>
            <div class="portada-depto">Departamento de Sistemas y Computación</div>
            <div class="portada-carrera">INGENIERÍA EN SISTEMAS COMPUTACIONALES</div>

            <div class="portada-campo-etiq">Asignatura:</div>
            <div class="portada-campo-val">INGENIERÍA DE DATOS (CMD-2602)</div>
            <div class="portada-sub">Proyecto Integrador Colegiado con Análisis Estadístico para Ciencia de Datos y Calidad en SI</div>

            <div class="portada-campo-etiq">Actividad:</div>
            <div class="portada-campo-val">[E4] Trusted Data Lab: Reporte Técnico Final, Demo Day y Cierre</div>
            <div class="portada-sub">Observatorio CITRO-DATA LAB COLIMA (Etiqueta Git: e4, Sello TDL 6/6)</div>

            <div class="portada-campo-etiq">Alumno:</div>
            <div class="portada-campo-val">Norberto Daniel Escareño Montaño</div>
            <div class="portada-campo-val">23460323</div>
            <div class="portada-sub">Repositorio: https://github.com/NorbertoDaniel65/tdl-escareno-limon-colima</div>

            <div class="portada-campo-etiq">Docente:</div>
            <div class="portada-campo-val">ARMANDO ROMÁN GALLARDO HEREDIA</div>
            <div class="portada-sub">Análisis Estadístico: Mónico Joel Sánchez Velasco</div>
          </div>

          <div class="portada-pie">
            Villa de Álvarez, Colima; 3 de diciembre de 2026
          </div>
        </div>

        <div class="salto-pagina"></div>

        <h2>1. Resumen ejecutivo del observatorio</h2>
        <p>CITRO-DATA LAB COLIMA es un observatorio automatizado de datos abiertos para la cadena productiva del limón mexicano con semilla #5 (<em>Citrus aurantifolia</em>) en el estado de Colima. Su diseño partió de una entrevista de campo de 22 minutos realizada en el corredor Tecomán y Colima, donde se comprobó que muchas negociaciones en báscula ocurren sin consultar precios mayoristas oficiales ni medir el estrés climático acumulado de las huertas. En un embarque estándar de 20 toneladas, una variación de $3.00 a $6.00 MXN/kg representa entre $60,000 y $120,000 MXN por camión.</p>
        <p>Al cierre de la Etapa E4 el sistema acumula <strong>{op['horas_operacion_continuas']} horas continuas de operación</strong> en GitHub Actions (del 9 de noviembre al 3 de diciembre de 2026) con <strong>{op['operaciones_exitosas_bitacora']} ejecuciones exitosas</strong>, una disponibilidad del <strong>{op['ultimos_14_dias_post_aud01']['disponibilidad_14d_pct']}% en los últimos 14 días</strong> ({op['ultimos_14_dias_post_aud01']['operaciones_exitosas']}/{op['ultimos_14_dias_post_aud01']['operaciones_totales']} corridas sin fallas desde el cierre de AUD-01) y <strong>{op['disponibilidad_acumulada_pct']}% acumulada</strong>. El observatorio cuenta con el <strong>Sello TDL Certificado (6 de 6 criterios cumplidos)</strong>, cero secretos expuestos y cero datos personales.</p>

        <table class="tabla-datos">
          <tr>
            <th>Pregunta del cliente</th>
            <th>Disciplina</th>
            <th>Evidencia principal verificada en CITRO-DATA LAB COLIMA</th>
          </tr>
          <tr>
            <td>¿De dónde sacaste esos datos?</td>
            <td>Ingeniería de Datos</td>
            <td>3 fuentes abiertas auditadas (Open-Meteo CC BY 4.0, SNIIM Datos Abiertos MX, OSM/INEGI ODbL 1.0), arquitectura Medallion, 101 registros detenidos en cuarentena sin borrado silencioso, 100% de linaje SHA-256 en 310 registros Oro y optimización Parquet 12.15x más rápida.</td>
          </tr>
          <tr>
            <td>¿Cómo sabes que es cierto?</td>
            <td>Análisis Estadístico</td>
            <td>Pronóstico SARIMA con MAPE de {h1['mape_prueba_2025_pct']}% en prueba 2025 y Ljung-Box p = {h1['ljung_box_lag12_p']:.3f}; experimento factorial 2³ confirmado dentro del IC 95%; PCA (79.39% varianza en 3 índices) y MANOVA significativo en municipios (Wilks = {h3['manova_municipios_wilks']:.4f}) y mercados (Wilks = {h3['manova_mercados_wilks']:.4f}).</td>
          </tr>
          <tr>
            <td>¿Por qué debería confiar en tu sistema?</td>
            <td>Calidad en SI</td>
            <td>ISO/IEC 25010 ({psp['iso_25010_score']}/100), ISO/IEC 25012 ({psp['iso_25012_score']}/100), 5/5 hallazgos de auditoría cerrados (0 críticos abiertos), MoProSoft y CMMI Nivel 3, 27 sesiones PSP (13 defectos cerrados, Yield 100% en E3) y Sello TDL 6/6.</td>
          </tr>
        </table>

        <h2>2. Arquitectura por capas, fuentes y ética de datos</h2>
        <p>El pipeline separa responsabilidades en cuatro directorios bajo <code>data/</code> para asegurar trazabilidad y recuperación determinista: <code>bronce/</code> guarda los archivos crudos junto con su ficha criptográfica <code>.meta.json</code> (hash SHA-256 y marca UTC); <code>cuarentena/</code> conserva todo dato rechazado con la regla violada; <code>plata/</code> aloja tablas limpias, imputadas y tipadas; y <code>oro/</code> publica las tablas integradas en formato columnar Apache Parquet (ZSTD/Snappy) con espejo CSV UTF-8 y diccionario formal (<code>data/oro/diccionario_datos.md</code>).</p>

        <table class="tabla-datos">
          <tr>
            <th>Fuente primaria</th>
            <th>Cobertura y volumen en Bronce</th>
            <th>Licencia y robots.txt</th>
            <th>Sesgo conocido y mitigación aplicada</th>
          </tr>
          <tr>
            <td>Open-Meteo API (Copernicus ERA5-Land)</td>
            <td>7,304 registros diarios (2021 a 2025, 4 municipios) más snapshots diarios automáticos.</td>
            <td>CC BY 4.0. Archivo robots.txt archivado; 4 peticiones diarias (&lt;0.04% cuota) con pausa &ge; 1.5 s.</td>
            <td>Malla satelital de ~9 km suaviza microclimas locales. Mitigado con índice ponderado SIAP (55/22/15/8%) y reglas RN-01 y RN-03.</td>
          </tr>
          <tr>
            <td>SNIIM (Secretaría de Economía)</td>
            <td>240 registros mensuales (60 meses x 4 plazas: Colima, GDL, CDMX, Monterrey) y monitoreo diario.</td>
            <td>Libre Uso de Datos Abiertos del Gobierno de México. Sin bloqueo en robots.txt.</td>
            <td>Mide precio mayorista en central, no en huerta. Mitigado calculando diferenciales netos y preservando choques reales de 2022 y 2024.</td>
          </tr>
          <tr>
            <td>OpenStreetMap (Nominatim / Overpass) e INEGI</td>
            <td>10 polígonos municipales de Colima y 1,164 nodos agrologísticos en caja estatal.</td>
            <td>ODbL 1.0 + INEGI. Lista blanca y filtro regex con 0 columnas PII (LFPDPPP).</td>
            <td>Cobertura voluntaria desigual (VGI) y MultiPolygon insular de Tecomán. Mitigado con sjoin(within), polígono continental EPSG:32613 y pesos SIAP.</td>
          </tr>
        </table>

        <h3>2.1 Puertas de calidad, cuarentena y linaje registro por registro</h3>
        <p>El módulo <code>pipeline/puerta_calidad.py</code> valida tipos, rangos físicos y cuatro reglas de dominio (RN-01 coherencia térmica, RN-02 orden de precios, RN-03 balance hídrico y RN-04 catálogos oficiales) usando contratos <code>pandera.pandas</code>. De 7,555 registros tabulares auditados, 7,544 pasaron a Capa Plata y 11 se apartaron en <code>data/cuarentena/cuarentena_registros.csv</code>. En la capa geoespacial (<code>pipeline/geoespacial_e2.py</code>), la unión espacial <code>gpd.sjoin(..., predicate="within")</code> validó 1,074 nodos dentro de Colima y apartó 90 puntos de Jalisco y Michoacán en <code>cuarentena_geoespacial_e2.csv</code>. El módulo <code>pipeline/linaje_datos.py</code> incrusta 6 columnas de trazabilidad en el 100% de los 310 registros maestros de Capa Oro.</p>

        <img class="figura" src="{fig_e2_geo}" alt="Mapa geoespacial citrícola de Colima">

        <h3>2.2 Optimización medida del pipeline y dataset publicado (CC BY 4.0)</h3>
        <p>En E3 se trasladó a producción el tratamiento ganador del experimento factorial 2³ (<code>4 hilos ThreadPoolExecutor + pandera.pandas vectorizado + Apache Parquet ZSTD/Snappy</code>) mediante <code>pipeline/optimizacion_dataset_e3.py</code>. Sobre 10 réplicas aleatorizadas del flujo completo Bronce a Oro, la latencia media bajó de 4,253.18 ms a 349.93 ms (<strong>{h2['speedup_produccion_e3']}x más rápido, -{h2['reduccion_tiempo_e3_pct']}% de tiempo</strong>), el pico de memoria RAM medido con <code>tracemalloc</code> cayó en <strong>{h2['reduccion_ram_e3_pct']}%</strong> y el consumo en disco disminuyó <strong>{h2['reduccion_disco_zstd_pct']}%</strong> en Parquet ZSTD (compresión 7.88x) con 0.0% de errores. El dataset maestro <code>CITRO_DATA_LAB_COLIMA_DATASET_ORO_v1.parquet</code> (240 filas x 64 columnas, 0 nulos) se publicó bajo licencia abierta CC BY 4.0 junto con su ficha técnica <code>docs/E3/datasheet.md</code>.</p>

        <img class="figura" src="{fig_e3_opt}" alt="Optimización medida del pipeline antes y después">

        <h2>3. Resultados estadísticos y validación de supuestos (E1 a E3)</h2>
        <h3>3.1 Series de tiempo y pronóstico 2026 (E1)</h3>
        <p>Sobre los 60 meses históricos (2021 a 2025) se justificó una descomposición multiplicativa porque la amplitud estacional escala con el nivel del precio (+55.4% en febrero y -25.8% en julio). Se ajustaron cuatro modelos sobre los primeros 48 meses y se evaluaron en los 12 meses de prueba de 2025. Ganó <code>SARIMA(1,1,0)(1,1,0)_12</code> en escala logarítmica con <strong>MAPE = {h1['mape_prueba_2025_pct']}%</strong> y MAE = ${h1['mae_mxn_kg']:.2f} MXN/kg, por debajo de Holt-Winters (6.66%), SES (21.74%) y Holt (24.22%). Los residuos aprobaron la prueba de Ljung-Box (p = {h1['ljung_box_lag12_p']:.3f} &gt; 0.05). Para 2026 se proyecta un pico de <strong>${h1['pico_2026_mxn_kg']:.2f} MXN/kg en marzo</strong> (IC 95%: ${h1['pico_2026_ic95'][0]:.2f} a ${h1['pico_2026_ic95'][1]:.2f}) y un mínimo de <strong>${h1['valle_2026_mxn_kg']:.2f} MXN/kg en agosto</strong> (IC 95%: ${h1['valle_2026_ic95'][0]:.2f} a ${h1['valle_2026_ic95'][1]:.2f}).</p>

        <img class="figura" src="{fig_e1_pron}" alt="Pronóstico SARIMA 2026 y diagnóstico de residuos">

        <h3>3.2 Experimento factorial 2³, ANOVA 2x3 y diseño fraccionado 2^(4-1) (E2)</h3>
        <p>Se ejecutaron 84 corridas reales en entorno local aislado sin generar tráfico externo (<code>pipeline/experimento_doe_e2.py</code>). En el factorial completo 2³ (24 corridas aleatorizadas, 3 réplicas, 3 bloques, R² = 0.9981), el formato Parquet (-126.2 ms) y la validación Pandera vectorizada (-123.8 ms) concentraron la mayor mejora. La Puerta 3 de residuos aprobó normalidad (Shapiro-Wilk p = 0.403), homocedasticidad (Levene p = 0.767) e independencia (Durbin-Watson = 2.028). En la corrida de confirmación (n = 5), el óptimo A+B+C+ promedió 70.93 ms dentro del IC 95% predicho [56.93, 82.90] ms. El diseño 2x3 confirmó efectos aditivos sin interacción (p = 0.774), y el fraccionado 2^(4-1) Resolución IV (I = ABCD) demostró un ahorro exacto del 50% en corridas manteniendo los efectos principales libres de interacciones dobles.</p>

        <h3>3.3 Análisis multivariado: normalidad, PCA y MANOVA (E3)</h3>
        <p>Se depuró la matriz a 8 variables bioclimáticas continuas linealmente independientes (rango matricial 8, corrigiendo el Defecto #11). Ante la asimetría natural de la lluvia tropical, se cumplió la Puerta 3 aplicando la transformación Yeo-Johnson: la curtosis multivariada de Mardia aprobó normalidad (p = 0.178) y la correlación Q-Q de Mahalanobis subió a <strong>r = {h3['qq_mahalanobis_r_yeo_johnson']:.4f}</strong> (96.67% dentro de Chi² al 95%). El PCA sobre variables estandarizadas condensó el <strong>{h3['varianza_3pc_pct']}% de la varianza en tres componentes con nombre de negocio</strong> (PC1 Estrés Termo-Evaporativo 36.08%, PC2 Humedad Pluvial Tropical 29.75% y PC3 Turbulencia Eólica Costera 13.56%).</p>
        <p>El MANOVA demostró diferencias conjuntas altamente significativas entre los 4 municipios (<strong>Wilks = {h3['manova_municipios_wilks']:.4f}, Pillai = {h3['manova_municipios_pillai']:.4f}, p &lt; 10⁻¹¹⁴</strong>) y entre las 4 centrales de abasto nacionales (<strong>Wilks = {h3['manova_mercados_wilks']:.4f}, Pillai = {h3['manova_mercados_pillai']:.4f}, p &lt; 10⁻¹⁰⁵</strong>), respaldados por 1,000 permutaciones no paramétricas (p = 0.001). Correr 8 ANOVAs separados a alfa = 0.05 habría inflado el riesgo de error Tipo I global a <strong>{h3['error_tipo_I_anovas_separados_pct']}%</strong>.</p>

        <img class="figura" src="{fig_e3_pca}" alt="Gráfica de sedimentación y Biplot PCA de municipios">

        <h2>4. Sistema de calidad, auditoría, PSP y Sello TDL</h2>
        <p>La calidad del producto y de los datos se midió con normas internacionales: <strong>ISO/IEC 25010 = {psp['iso_25010_score']}/100</strong> e <strong>ISO/IEC 25012 = {psp['iso_25012_score']}/100</strong>. Todos los hallazgos de auditoría (AUD-01 a AUD-05) se cerraron con evidencia en código y pruebas (0 hallazgos críticos, mayores o menores abiertos). En la autoevaluación de modelos de proceso el observatorio alcanzó <strong>Nivel 3 (Definido) en MoProSoft (NMX-I-059-NYCE) y CMMI v2.0</strong>, y aplicó prácticas de DataOps, observabilidad de datos, DevSecOps y gobernanza de IA bajo ISO/IEC 42001:2023.</p>

        <table class="tabla-datos">
          <tr>
            <th>Etapa PSP</th>
            <th>Sesiones</th>
            <th>Horas netas</th>
            <th>Defectos cerrados</th>
            <th>Eliminados en revisión</th>
            <th>Yield revisión</th>
          </tr>
          {filas_psp}
          <tr>
            <td><strong>Total E0 a E4</strong></td>
            <td><strong>{psp['sesiones_totales']}</strong></td>
            <td><strong>{psp['horas_netas_totales']:.2f} h</strong></td>
            <td><strong>{psp['defectos_totales_cerrados']} (100% cerrados)</strong></td>
            <td><strong>5</strong></td>
            <td><strong>100.0% en E3</strong></td>
          </tr>
        </table>

        <img class="figura" src="{fig_e3_sello}" alt="Retrospectiva PSP y certificación Sello TDL">

        <h2>5. Modelo de negocio y sostenibilidad</h2>
        <p>El observatorio opera hoy en su versión MVP con un costo de infraestructura de <strong>$0 MXN/mes</strong> (Open-Meteo, SNIIM, OSM, GitHub Actions y Streamlit Community Cloud). Para operar comercialmente con servidor dedicado sin suspensión, dominio propio, alertas por WhatsApp/correo y respaldos automáticos, el costo fijo mensual estimado es de <strong>$1,850 MXN/mes</strong>.</p>

        <table class="tabla-datos">
          <tr>
            <th>Plan comercial</th>
            <th>Cliente objetivo</th>
            <th>Precio mensual</th>
            <th>Propuesta y justificación económica</th>
          </tr>
          <tr>
            <td>Plan Comunitario</td>
            <td>Productores locales de Colima</td>
            <td>$0 MXN/mes</td>
            <td>Tablero público abierto, semáforo 2026, mapa geoespacial y dataset CC BY 4.0. Canal de confianza y adopción.</td>
          </tr>
          <tr>
            <td>Plan Empacadora Pro</td>
            <td>Empacadoras de Tecomán y Armería</td>
            <td>$2,500 MXN/mes</td>
            <td>Reporte semanal PDF, margen neto contra GDL/CDMX/MTY y alertas tempranas PC1. Se cubre con 1 solo cliente (ROI de 24x por camión).</td>
          </tr>
          <tr>
            <td>Plan DaaS / API</td>
            <td>Comercializadoras y agroindustrias</td>
            <td>$6,500 MXN/mes</td>
            <td>Acceso diario a Capa Oro en Parquet con linaje SHA-256 al 100% y auditoría trimestral ISO/IEC 25012.</td>
          </tr>
        </table>

        <h2>6. Guía de reproducción y operación para terceros</h2>
        <p>Cualquier ingeniero o auditor externo puede clonar el repositorio en la etiqueta <code>e4</code> y reproducir todos los resultados numéricos, gráficas, pruebas y el tablero interactivo con semillas deterministas (<code>23460323</code>):</p>
        <pre class="bloque-codigo">git clone https://github.com/NorbertoDaniel65/tdl-escareno-limon-colima.git
cd tdl-escareno-limon-colima
git checkout e4
pip install -r requirements.txt

# 1. Reproducir captura diaria y puerta de calidad
python -m extractores.ejecutar_captura --modo diario
python -m pipeline.puerta_calidad

# 2. Verificar determinísticamente todas las etapas (E0 a E4) y correr pytest
python -m pipeline.verificar_e0
python -m pipeline.verificar_e1
python -m pipeline.verificar_e2
python -m pipeline.verificar_e3
python -m pipeline.verificar_e4
pytest -v

# 3. Abrir el observatorio interactivo en el navegador
streamlit run tablero/app.py</pre>

        <h2>7. Lecciones aprendidas y cierre del proyecto</h2>
        <p>Operar un observatorio de datos reales durante cuatro semanas demostró que la confiabilidad no se improvisa al final: los incidentes reales de <code>api.open-meteo.com</code> en noviembre (Defectos #5 y #8), el centroide insular de Tecomán (Defecto #9) y la colinealidad en la matriz de covarianzas (Defecto #11) solo se descubren cuando los scripts corren contra datos reales y se someten a puertas de calidad estrictas. La historia completa por etapa y la declaración transparente del uso de IA generativa (Antigravity / Gemini) se encuentran documentadas en <code>docs/relatoria-final.md</code>.</p>
      </td>
    </tr>
  </tbody>
</table>
</body>
</html>
"""

    pdf_main = ROOT_DIR / "docs" / "reporte-final.pdf"
    html_tmp = ROOT_DIR / "docs" / "E4" / "_temp_reporte_final.html"
    _render_html_a_pdf(html, html_tmp, pdf_main)

    shutil.copy2(pdf_main, ROOT_DIR / "docs" / "E4" / "Entrega_E4_Escareno_Norberto.pdf")
    shutil.copy2(pdf_main, ROOT_DIR.parent / "Entrega_E4_Escareno_Norberto.pdf")
    return pdf_main


def generar_reporte_inteligencia_cliente_pdf() -> Path:
    """Genera el Reporte de Inteligencia de exactamente 2 páginas para el cliente citrícola."""
    logo_tecnm = _img_b64(PLANTILLA_DIR / "logo_tecnm.png")
    logo_itc = _img_b64(PLANTILLA_DIR / "logo_itcolima.png")
    fig_pron = _img_b64(ROOT_DIR / "docs" / "E1" / "figuras" / "fig5_pronostico_final_ic95_residuos.png")
    fig_pca = _img_b64(ROOT_DIR / "docs" / "E3" / "figuras" / "fig2_pca_sedimentacion_y_biplot_municipios_e3.png")

    res_e4 = json.loads((ORO_DIR / "resumen_cierre_e4.json").read_text(encoding="utf-8"))
    op = res_e4["operacion_acumulada_e0_e4"]
    h1 = res_e4["hallazgos_principales"]["hallazgo_1_pronostico_sarima"]
    h3 = res_e4["hallazgos_principales"]["hallazgo_3_multivariado_pca_manova"]

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Reporte de Inteligencia para el Cliente - CITRO-DATA LAB COLIMA</title>
<style>
  {_css_base_tecnm(compacto_cliente=True)}
  p, li {{ font-size: 12pt; margin: 3px 0 4px 0; }}
  h1 {{ font-size: 16pt; margin: 2px 0 4px 0; }}
  h2 {{ font-size: 16pt; margin: 8px 0 4px 0; }}
  h3 {{ font-size: 14pt; margin: 6px 0 3px 0; }}
  .meta-cliente {{ font-size: 10.5pt; margin: 0 0 6px 0; color: #222222; }}
  .figura-compacta {{ width: 96%; max-height: 54mm; object-fit: contain; display: block; margin: 4px auto 6px auto; border: 1px solid #d1d5db; }}
</style>
</head>
<body>
<table class="marco-pagina">
  <thead>
    <tr>
      <td>
        <table class="encabezado-institucional" style="margin-bottom: 4px;">
          <tr>
            <td style="text-align:left; width:50%;"><img class="logo-izq" style="height:38px;" src="{logo_tecnm}" alt="TecNM"></td>
            <td style="text-align:right; width:50%;"><img class="logo-der" style="height:42px;" src="{logo_itc}" alt="IT Colima"></td>
          </tr>
        </table>
      </td>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <h1>Reporte de inteligencia citrícola 2026: CITRO-DATA LAB COLIMA</h1>
        <div class="meta-cliente">
          Para: Empacadoras, asociaciones de productores y comercializadoras de limón mexicano #5 en Colima |
          Autor: Norberto Daniel Escareño Montaño (23460323) | Corte: 3 de diciembre de 2026 | Sello TDL 6/6
        </div>

        <p>En el corredor Tecomán y Armería una diferencia de $3 a $6 MXN/kg en un camión de 20 toneladas representa entre $60,000 y $120,000 MXN por viaje. Este reporte resume tres hallazgos comprobados sobre 60 meses de clima real (Open-Meteo), 60 meses de precios oficiales (SNIIM) y 1,074 puntos de infraestructura en Colima (OpenStreetMap e INEGI), conservando de forma transparente sus márgenes de incertidumbre.</p>

        <h3>Hallazgo 1. Calendario de precios 2026 y margen de incertidumbre</h3>
        <p>El modelo estacional SARIMA logró un error promedio de <strong>{h1['mape_prueba_2025_pct']}%</strong> ($0.89 MXN/kg) sobre los 12 meses reales de 2025. Para 2026 señala dos ventanas claras: precios altos de <strong>enero a abril</strong>, con pico proyectado en <strong>marzo de ${h1['pico_2026_mxn_kg']:.2f} MXN/kg</strong> (rango probable al 95%: ${h1['pico_2026_ic95'][0]:.2f} a ${h1['pico_2026_ic95'][1]:.2f}), y cosecha pico de <strong>junio a octubre</strong> con mínimo esperado en <strong>agosto de ${h1['valle_2026_mxn_kg']:.2f} MXN/kg</strong> (rango al 95%: ${h1['valle_2026_ic95'][0]:.2f} a ${h1['valle_2026_ic95'][1]:.2f}). El intervalo se abre hacia el segundo semestre porque ningún modelo prevé tormentas ni cierres carreteros; por ello el tablero recalcula cada mes.</p>
        <p><strong>Recomendación:</strong> priorizar riegos de auxilio desde noviembre y diciembre para llegar con calibre #4 y #5 a febrero y marzo. En julio y agosto desviar fruta de segunda a destilación de aceite esencial en Tecomán en lugar de vender sin piso en báscula.</p>

        <img class="figura-compacta" src="{fig_pron}" alt="Pronóstico SARIMA 2026 con banda de confianza">

        <div class="salto-pagina"></div>

        <h3>Hallazgo 2. Ventajas logísticas y diferencias reales entre plazas</h3>
        <p>El cruce geoespacial ubicó 874 huertas, 169 empaques o bodegas, 18 mercados y 13 comercios frutícolas en Colima (separando 90 puntos fuera del estado en cuarentena). Tecomán (55% estatal) queda a 54.1 km del Puerto de Manzanillo y 39.7 km de la Autopista 54D hacia Guadalajara; Armería (22%) está a 31.5 km del puerto. El análisis MANOVA sobre las cuatro centrales mayoristas (Wilks = {h3['manova_mercados_wilks']:.4f}, p &lt; 10⁻¹⁰⁵) confirmó que Colima, Guadalajara, CDMX y Monterrey tienen precios y márgenes distintos: Guadalajara suele pagar +$5 a +$6 MXN/kg sobre origen, y CDMX o Monterrey alcanzan +$9 a +$12 MXN/kg en escasez.</p>
        <p><strong>Recomendación:</strong> antes de cerrar venta en báscula local, revisar el diferencial libre de flete y merma en el tablero. Consolidar viajes de 20 toneladas entre dos o tres productores cuando el diferencial supere flete más 3% de merma protege hasta $120,000 MXN por embarque.</p>

        <h3>Hallazgo 3. Cuatro microclimas distintos y alerta temprana de escasez</h3>
        <p>El análisis multivariado de 8 variables climáticas (PCA y MANOVA, Wilks = {h3['manova_municipios_wilks']:.4f}, p &lt; 10⁻¹¹⁴) comprobó que los cuatro municipios no responden igual al clima. Tres indicadores explican el 79.39% del comportamiento: estrés termo-evaporativo (36.08%), humedad pluvial de verano (29.75%) y viento costero (13.56%). Colima capital registra el mayor calor diurno (&ge;35 °C), mientras Manzanillo y Tecomán muestran moderación costera. Cuando Tecomán o Armería combinan calor seco alto con baja lluvia, el árbol tira flor y la menor oferta presiona el precio al alza de 1 a 3 meses después.</p>
        <p><strong>Recomendación:</strong> consultar la pestaña Mapa PCA entre febrero y mayo para anticipar riegos de protección y planear contratos de venta de fruta de primera con 6 a 8 semanas de ventaja.</p>

        <img class="figura-compacta" src="{fig_pca}" alt="Mapa multivariado PCA de los cuatro municipios de Colima">

        <div class="cuadro-resumen" style="font-size: 10.5pt; padding: 6px 9px; margin-top: 4px;">
          <strong>Garantía de confianza (Sello TDL 6/6):</strong> {op['horas_operacion_continuas']} horas de captura automática ({op['ultimos_14_dias_post_aud01']['disponibilidad_14d_pct']}% disponibilidad en los últimos 14 días), 100% de completitud en Capa Oro, 100% de linaje SHA-256, 101 datos defectuosos apartados en cuarentena, 0 datos personales y dataset público CC BY 4.0 en <code>github.com/NorbertoDaniel65/tdl-escareno-limon-colima</code>.
        </div>
      </td>
    </tr>
  </tbody>
</table>
</body>
</html>
"""

    pdf_cli = ROOT_DIR / "docs" / "E4" / "reporte-inteligencia-cliente.pdf"
    html_tmp = ROOT_DIR / "docs" / "E4" / "_temp_reporte_cliente.html"
    _render_html_a_pdf(html, html_tmp, pdf_cli)
    shutil.copy2(pdf_cli, ROOT_DIR.parent / "Reporte_Inteligencia_Cliente_CitroDataLab.pdf")
    return pdf_cli


if __name__ == "__main__":
    p_tec = generar_reporte_tecnico_final_pdf()
    p_cli = generar_reporte_inteligencia_cliente_pdf()
    print(f"[OK] Reporte Técnico Final PDF: {p_tec} ({p_tec.stat().st_size:,} bytes)")
    print(f"[OK] Reporte Inteligencia Cliente PDF: {p_cli} ({p_cli.stat().st_size:,} bytes)")
