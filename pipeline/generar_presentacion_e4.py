"""
Generador de la Presentación Ejecutiva para el Demo Day (Pitch de 7 minutos, Entrega E4):
  - docs/E4/Presentacion_DemoDay_CitroDataLab.html (interactiva 16:9 con navegación teclado)
  - docs/E4/Presentacion_DemoDay_CitroDataLab.pdf (10 diapositivas widescreen)

Usa la paleta oficial costera de Colima (#304C53, #BC6C50, #DDAD9C, #5A2F25, #AFE0E7)
y el logotipo del observatorio (tablero/assets/logo_citrodata.png).

Autor: Norberto Daniel Escareño Montaño (23460323)
"""

from __future__ import annotations

import base64
import json
from pathlib import Path
import shutil
import subprocess

ROOT_DIR = Path(__file__).resolve().parents[1]
ORO_DIR = ROOT_DIR / "data" / "oro"
E4_DIR = ROOT_DIR / "docs" / "E4"


def _img_b64(path: Path) -> str:
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def generar_presentacion_e4() -> tuple[Path, Path]:
    E4_DIR.mkdir(parents=True, exist_ok=True)
    res = json.loads((ORO_DIR / "resumen_cierre_e4.json").read_text(encoding="utf-8"))
    op = res["operacion_acumulada_e0_e4"]
    h1 = res["hallazgos_principales"]["hallazgo_1_pronostico_sarima"]
    h2 = res["hallazgos_principales"]["hallazgo_2_ingenieria_doe_y_optimizacion"]
    h3 = res["hallazgos_principales"]["hallazgo_3_multivariado_pca_manova"]
    psp = res["calidad_y_psp_total_e0_e4"]

    logo = _img_b64(ROOT_DIR / "tablero" / "assets" / "logo_citrodata.png")
    fig_pron = _img_b64(ROOT_DIR / "docs" / "E1" / "figuras" / "fig5_pronostico_final_ic95_residuos.png")
    fig_geo = _img_b64(ROOT_DIR / "docs" / "E2" / "figuras" / "fig1_mapa_geoespacial_colima_e2.png")
    fig_doe = _img_b64(ROOT_DIR / "docs" / "E2" / "figuras" / "fig3_doe_factorial_2_3_efectos_pareto.png")
    fig_pca = _img_b64(ROOT_DIR / "docs" / "E3" / "figuras" / "fig2_pca_sedimentacion_y_biplot_municipios_e3.png")
    fig_opt = _img_b64(ROOT_DIR / "docs" / "E3" / "figuras" / "fig4_optimizacion_pipeline_antes_despues_e3.png")
    fig_sello = _img_b64(ROOT_DIR / "docs" / "E3" / "figuras" / "fig5_retrospectiva_psp_modelos_y_sello_tdl_e3.png")

    html = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Demo Day Pitch 7 min - CITRO-DATA LAB COLIMA</title>
<style>
  @page {{
    size: 1280px 720px;
    margin: 0;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: 'Segoe UI', Arial, sans-serif;
    background: #1B2B30;
    color: #24353A;
  }}
  .slide {{
    width: 1280px;
    height: 720px;
    background: #FAF7F5;
    position: relative;
    overflow: hidden;
    padding: 44px 56px 40px 56px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
    margin: 0 auto;
  }}
  .slide.dark {{
    background: linear-gradient(135deg, #22383E 0%, #304C53 60%, #3B5B63 100%);
    color: #FFFFFF;
  }}
  .topbar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 14px;
  }}
  .brand-mini {{
    display: flex;
    align-items: center;
    gap: 10px;
    font-weight: 800;
    font-size: 14px;
    letter-spacing: 0.06em;
    color: #304C53;
  }}
  .slide.dark .brand-mini {{ color: #AFE0E7; }}
  .brand-mini img {{ width: 32px; height: 32px; border-radius: 8px; }}
  .pill {{
    display: inline-block;
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.04em;
    background: #EAF6F8;
    color: #304C53;
    border: 1px solid #AFE0E7;
  }}
  .pill.terra {{ background: #BC6C50; color: #FFFFFF; border-color: #BC6C50; }}
  .pill.dark {{ background: rgba(175,224,231,0.16); color: #AFE0E7; border-color: rgba(175,224,231,0.35); }}
  .kicker {{
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #BC6C50;
    margin-bottom: 6px;
  }}
  .slide.dark .kicker {{ color: #DDAD9C; }}
  h1 {{
    font-size: 48px;
    line-height: 1.08;
    font-weight: 800;
    color: #FFFFFF;
    margin-bottom: 16px;
  }}
  h1 span {{ color: #AFE0E7; }}
  h2 {{
    font-size: 32px;
    line-height: 1.16;
    font-weight: 800;
    color: #304C53;
    margin-bottom: 10px;
  }}
  .lead {{
    font-size: 19px;
    line-height: 1.48;
    color: #E7F2F4;
    max-width: 820px;
  }}
  .sub {{
    font-size: 16px;
    line-height: 1.45;
    color: #5A6D72;
    margin-bottom: 14px;
  }}
  .grid-2 {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 24px;
    flex: 1;
    align-items: center;
  }}
  .grid-2-wide {{
    display: grid;
    grid-template-columns: 1.35fr 1fr;
    gap: 24px;
    flex: 1;
    align-items: center;
  }}
  .grid-3 {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 18px;
    margin-top: 12px;
  }}
  .grid-4 {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 14px;
    margin: 12px 0;
  }}
  .card {{
    background: #FFFFFF;
    border: 1px solid #E6DCD6;
    border-radius: 16px;
    padding: 20px 22px;
    box-shadow: 0 6px 18px rgba(48,76,83,0.06);
  }}
  .card.accent-t {{ border-top: 5px solid #BC6C50; }}
  .card.accent-p {{ border-top: 5px solid #304C53; }}
  .card.accent-c {{ border-top: 5px solid #5A2F25; }}
  .card.accent-b {{ border-top: 5px solid #AFE0E7; }}
  .kpi-num {{
    font-size: 34px;
    font-weight: 800;
    color: #304C53;
    line-height: 1.1;
    margin: 4px 0;
  }}
  .kpi-num.terra {{ color: #BC6C50; }}
  .kpi-lbl {{
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #5A6D72;
  }}
  .kpi-sub {{
    font-size: 13px;
    color: #5A6D72;
    margin-top: 4px;
  }}
  .fig-box {{
    background: #FFFFFF;
    border: 1px solid #E6DCD6;
    border-radius: 16px;
    padding: 10px;
    text-align: center;
  }}
  .fig-box img {{
    width: 100%;
    max-height: 410px;
    object-fit: contain;
    border-radius: 8px;
  }}
  ul.clean {{
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 10px;
  }}
  ul.clean li {{
    font-size: 15.5px;
    line-height: 1.42;
    padding-left: 18px;
    position: relative;
  }}
  ul.clean li::before {{
    content: "";
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #BC6C50;
    position: absolute;
    left: 0;
    top: 8px;
  }}
  .footer {{
    display: flex;
    justify-content: space-between;
    font-size: 12px;
    color: #5A6D72;
    padding-top: 10px;
  }}
  .slide.dark .footer {{ color: #C2D8DD; }}
  .hero-stats {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
    margin-top: 28px;
  }}
  .hero-stat {{
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(175,224,231,0.28);
    border-radius: 14px;
    padding: 16px 18px;
  }}
  .hero-stat .v {{ font-size: 30px; font-weight: 800; color: #FFFFFF; }}
  .hero-stat .k {{ font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em; color: #AFE0E7; font-weight: 700; }}
  .hero-stat .s {{ font-size: 12.5px; color: #DDAD9C; margin-top: 4px; }}
  @media screen {{
    body {{ padding: 18px 0; }}
    .slide {{ margin-bottom: 20px; border-radius: 10px; box-shadow: 0 18px 40px rgba(0,0,0,0.35); }}
  }}
</style>
</head>
<body>

<!-- SLIDE 1: PORTADA -->
<section class="slide dark">
  <div class="topbar">
    <div class="brand-mini"><img src="{logo}" alt="Logo"><span>CITRO-DATA LAB COLIMA</span></div>
    <span class="pill dark">SELLO TDL CERTIFICADO · 6 / 6 CRITERIOS</span>
  </div>
  <div>
    <div class="kicker">Demo Day · Proyecto Integrador Trusted Data Lab (E0 a E4)</div>
    <h1>Decide <span>cuándo cortar</span> y dónde vender el limón de Colima.</h1>
    <p class="lead">Observatorio automatizado de clima, precios mayoristas oficiales e infraestructura geoespacial para sustituir rumores en báscula por evidencia estadística auditable.</p>
    <div class="hero-stats">
      <div class="hero-stat"><div class="k">Precisión SARIMA</div><div class="v">{100 - h1['mape_prueba_2025_pct']:.1f}%</div><div class="s">MAPE {h1['mape_prueba_2025_pct']}% en prueba 2025</div></div>
      <div class="hero-stat"><div class="k">Optimización E3</div><div class="v">{h2['speedup_produccion_e3']}x</div><div class="s">Parquet ZSTD · -{h2['reduccion_disco_zstd_pct']}% disco</div></div>
      <div class="hero-stat"><div class="k">Mapa Multivariado</div><div class="v">{h3['varianza_3pc_pct']}%</div><div class="s">3 PCs · MANOVA p &lt; 10⁻¹¹⁴</div></div>
      <div class="hero-stat"><div class="k">Disponibilidad 14d</div><div class="v">{op['ultimos_14_dias_post_aud01']['disponibilidad_14d_pct']}%</div><div class="s">{op['horas_operacion_continuas']} h continuas en CI</div></div>
    </div>
  </div>
  <div class="footer">
    <span>Norberto Daniel Escareño Montaño (23460323) · TecNM — Instituto Tecnológico de Colima</span>
    <span>Etiqueta Git: e4 · 01 / 10</span>
  </div>
</section>

<!-- SLIDE 2: PROBLEMA REAL Y CLIENTE -->
<section class="slide">
  <div class="topbar">
    <div class="brand-mini"><img src="{logo}" alt="Logo"><span>CITRO-DATA LAB COLIMA</span></div>
    <span class="pill terra">0:00 – 0:50 · EL PROBLEMA REAL</span>
  </div>
  <div>
    <div class="kicker">Validación en campo (entrevista de 22 minutos en Tecomán y Colima)</div>
    <h2>Vender limón a ciegas cuesta hasta $120,000 MXN por camión.</h2>
    <p class="sub">Productores y empacadoras del Valle de Tecomán y Armería negocian el corte semanal con mensajes de WhatsApp sin consultar tablas oficiales del SNIIM ni cuantificar el estrés climático previo a la floración.</p>
    <div class="grid-3">
      <div class="card accent-t">
        <div class="kpi-lbl">Impacto económico por viaje</div>
        <div class="kpi-num terra">$60k – $120k</div>
        <div class="kpi-sub">Diferencia de $3 a $6 MXN/kg en un embarque estándar de 20 toneladas.</div>
      </div>
      <div class="card accent-p">
        <div class="kpi-lbl">Cuenca monitoreada</div>
        <div class="kpi-num">4 municipios</div>
        <div class="kpi-sub">Tecomán (55%), Armería (22%), Manzanillo (15%) y Colima (8% SIAP).</div>
      </div>
      <div class="card accent-c">
        <div class="kpi-lbl">Plazas de arbitraje</div>
        <div class="kpi-num">4 centrales</div>
        <div class="kpi-sub">Origen Colima frente a Guadalajara, CEDA CDMX y Mercado Estrella Monterrey.</div>
      </div>
    </div>
  </div>
  <div class="footer">
    <span>Fuente: Entrevista de campo documentada en docs/E0/propuesta.md (anonimizada bajo LFPDPPP)</span>
    <span>02 / 10</span>
  </div>
</section>

<!-- SLIDE 3: PREGUNTA 1 - DE DONDE SALEN LOS DATOS -->
<section class="slide">
  <div class="topbar">
    <div class="brand-mini"><img src="{logo}" alt="Logo"><span>CITRO-DATA LAB COLIMA</span></div>
    <span class="pill">0:50 – 2:10 · PREGUNTA 1: INGENIERÍA DE DATOS</span>
  </div>
  <div>
    <div class="kicker">¿De dónde sacaste esos datos?</div>
    <h2>Tres fuentes abiertas, arquitectura Medallion y cero borrado silencioso.</h2>
    <div class="grid-2-wide">
      <div class="fig-box"><img src="{fig_geo}" alt="Mapa geoespacial Colima"></div>
      <div class="card accent-p">
        <ul class="clean">
          <li><strong>Open-Meteo (CC BY 4.0):</strong> 7,304 registros diarios (60 meses) más captura diaria automática en GitHub Actions.</li>
          <li><strong>SNIIM Economía (Datos Abiertos MX):</strong> 240 cotizaciones mensuales de limón #5 en 4 centrales mayoristas.</li>
          <li><strong>OpenStreetMap + INEGI (ODbL 1.0):</strong> 10 polígonos municipales y 1,074 nodos validados con <code>sjoin(within)</code>; 0 datos personales.</li>
          <li><strong>Cuarentena auditable:</strong> 11 registros tabulares y 90 puntos fuera de Colima apartados con su regla violada.</li>
          <li><strong>Linaje al 100%:</strong> los 310 registros de Capa Oro trazan hasta su archivo Bronce y hash SHA-256.</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="footer">
    <span>Ética y legalidad en docs/etica-datos.md · Linaje verificable en pipeline/linaje_datos.py</span>
    <span>03 / 10</span>
  </div>
</section>

<!-- SLIDE 4: OPTIMIZACION Y DATASET PUBLICADO -->
<section class="slide">
  <div class="topbar">
    <div class="brand-mini"><img src="{logo}" alt="Logo"><span>CITRO-DATA LAB COLIMA</span></div>
    <span class="pill terra">INGENIERÍA E3 · OPTIMIZACIÓN PARQUET Y DATASHEET</span>
  </div>
  <div>
    <div class="kicker">Del experimento a producción</div>
    <h2>Pipeline 12.15x más rápido y dataset publicado con licencia CC BY 4.0.</h2>
    <div class="grid-4">
      <div class="card accent-t"><div class="kpi-lbl">Tiempo total</div><div class="kpi-num terra">-91.77%</div><div class="kpi-sub">4,253 ms a 350 ms (n = 10)</div></div>
      <div class="card accent-p"><div class="kpi-lbl">Memoria RAM pico</div><div class="kpi-num">-84.84%</div><div class="kpi-sub">22.4 MB a 3.4 MB (tracemalloc)</div></div>
      <div class="card accent-c"><div class="kpi-lbl">Espacio en disco</div><div class="kpi-num">-87.31%</div><div class="kpi-sub">Apache Parquet ZSTD (7.88x)</div></div>
      <div class="card accent-b"><div class="kpi-lbl">Dataset Oro v1</div><div class="kpi-num">100%</div><div class="kpi-sub">240x64 · 0 nulos · Datasheet</div></div>
    </div>
    <div class="fig-box"><img src="{fig_opt}" style="max-height:295px;" alt="Optimización pipeline"></div>
  </div>
  <div class="footer">
    <span>Paquete publicado: data/oro/CITRO_DATA_LAB_COLIMA_DATASET_ORO_v1.parquet y docs/E3/datasheet.md</span>
    <span>04 / 10</span>
  </div>
</section>

<!-- SLIDE 5: PREGUNTA 2 - HALLAZGO 1 SARIMA -->
<section class="slide">
  <div class="topbar">
    <div class="brand-mini"><img src="{logo}" alt="Logo"><span>CITRO-DATA LAB COLIMA</span></div>
    <span class="pill">2:10 – 3:55 · PREGUNTA 2: ANÁLISIS ESTADÍSTICO</span>
  </div>
  <div>
    <div class="kicker">Hallazgo 1 · Series de tiempo y pronóstico 2026 (E1)</div>
    <h2>SARIMA logra 3.04% de error en prueba y anticipa el pico de marzo.</h2>
    <div class="grid-2-wide">
      <div class="fig-box"><img src="{fig_pron}" alt="Pronóstico SARIMA 2026"></div>
      <div class="card accent-t">
        <ul class="clean">
          <li><strong>Selección por error fuera de muestra (2025):</strong> SARIMA logarítmico (MAPE 3.04%) superó a Holt-Winters (6.66%), SES (21.74%) y Holt (24.22%).</li>
          <li><strong>Supuestos aprobados:</strong> ruido blanco verificado en residuos con Ljung-Box (p = 0.777 &gt; 0.05).</li>
          <li><strong>Ventana de alta rentabilidad:</strong> pico en marzo 2026 de <strong>$43.05 MXN/kg</strong> (IC 95%: $36.74 a $50.44).</li>
          <li><strong>Temporada de cosecha pico:</strong> valle en agosto de <strong>$18.97 MXN/kg</strong> (IC 95%: $14.87 a $24.21); desviar segunda a aceite esencial.</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="footer">
    <span>Choques reales de 2022 ($46.63) y 2024 preservados · pipeline/series_tiempo_e1.py</span>
    <span>05 / 10</span>
  </div>
</section>

<!-- SLIDE 6: HALLAZGO 2 DOE -->
<section class="slide">
  <div class="topbar">
    <div class="brand-mini"><img src="{logo}" alt="Logo"><span>CITRO-DATA LAB COLIMA</span></div>
    <span class="pill">HALLAZGO 2 · DISEÑO DE EXPERIMENTOS (E2)</span>
  </div>
  <div>
    <div class="kicker">Causalidad demostrada con 84 corridas locales aisladas</div>
    <h2>Parquet y Pandera vectorizado explican 99.81% de la aceleración.</h2>
    <div class="grid-2-wide">
      <div class="fig-box"><img src="{fig_doe}" alt="Pareto y efectos DOE 2^3"></div>
      <div class="card accent-p">
        <ul class="clean">
          <li><strong>Factorial 2³ (r = 3, 3 bloques):</strong> Parquet (-126.2 ms) y Pandera vectorizado (-123.8 ms) dominan; paralelismo aporta -8.3 ms.</li>
          <li><strong>Puerta 3 de residuos aprobada:</strong> Shapiro-Wilk p = 0.403, Levene p = 0.767 y Durbin-Watson = 2.03.</li>
          <li><strong>Confirmación del óptimo A+B+C+ (n = 5):</strong> media observada 70.93 ms dentro del IC 95% predicho [56.93, 82.90] ms.</li>
          <li><strong>Fraccionado 2⁴⁻¹ (Resolución IV):</strong> 50% menos corridas manteniendo efectos principales sin alias con interacciones dobles.</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="footer">
    <span>Cero tráfico externo · Semilla 23460323 · pipeline/experimento_doe_e2.py</span>
    <span>06 / 10</span>
  </div>
</section>

<!-- SLIDE 7: HALLAZGO 3 PCA Y MANOVA -->
<section class="slide">
  <div class="topbar">
    <div class="brand-mini"><img src="{logo}" alt="Logo"><span>CITRO-DATA LAB COLIMA</span></div>
    <span class="pill terra">HALLAZGO 3 · MAPA MULTIVARIADO PCA Y MANOVA (E3)</span>
  </div>
  <div>
    <div class="kicker">Cuatro municipios y cuatro mercados estadísticamente distintos</div>
    <h2>Tres índices resumen 79.39% del clima; MANOVA controla el error Tipo I.</h2>
    <div class="grid-2-wide">
      <div class="fig-box"><img src="{fig_pca}" alt="Biplot PCA municipios"></div>
      <div class="card accent-c">
        <ul class="clean">
          <li><strong>Puerta 3 multivariada:</strong> matriz de rango completo (p = 8); transformación Yeo-Johnson alcanza Q-Q Mahalanobis r = 0.9986 y curtosis Mardia p = 0.178.</li>
          <li><strong>PCA con nombres de negocio:</strong> PC1 Estrés Termo-Evaporativo (36.1%), PC2 Humedad Pluvial (29.8%) y PC3 Viento Costero (13.6%).</li>
          <li><strong>MANOVA municipios y mercados:</strong> Wilks = 0.0706 (p &lt; 10⁻¹¹⁴) y 0.0991 (p &lt; 10⁻¹⁰⁵), confirmado con 1,000 permutaciones (p = 0.001).</li>
          <li><strong>Ventaja frente a 8 ANOVAs separados:</strong> evita inflar el error Tipo I global a 33.66%.</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="footer">
    <span>Mapa interactivo publicado en la pestaña Mapa PCA de tablero/app.py</span>
    <span>07 / 10</span>
  </div>
</section>

<!-- SLIDE 8: PREGUNTA 3 - CONFIANZA Y SELLO TDL -->
<section class="slide">
  <div class="topbar">
    <div class="brand-mini"><img src="{logo}" alt="Logo"><span>CITRO-DATA LAB COLIMA</span></div>
    <span class="pill">3:55 – 5:05 · PREGUNTA 3: CALIDAD Y SELLO TDL</span>
  </div>
  <div>
    <div class="kicker">¿Por qué debería confiar en tu sistema?</div>
    <h2>Sello TDL Certificado (6/6), 0 hallazgos abiertos y 100% disponibilidad 14d.</h2>
    <div class="grid-2-wide">
      <div class="fig-box"><img src="{fig_sello}" alt="Retrospectiva PSP y Sello TDL"></div>
      <div class="card accent-p">
        <ul class="clean">
          <li><strong>Operación real continua:</strong> {op['horas_operacion_continuas']} h en GitHub Actions; 28/28 corridas exitosas (100%) en los últimos 14 días.</li>
          <li><strong>Normas ISO medidas:</strong> ISO/IEC 25010 = {psp['iso_25010_score']}/100 e ISO/IEC 25012 = {psp['iso_25012_score']}/100 (100% completitud).</li>
          <li><strong>Auditoría y madurez:</strong> 5/5 hallazgos cerrados (0 críticos abiertos), MoProSoft y CMMI Nivel 3 Definido.</li>
          <li><strong>Disciplina PSP (E0 a E4):</strong> {psp['sesiones_totales']} sesiones ({psp['horas_netas_totales']} h), 13 defectos cerrados y Yield de revisión de 100% en E3.</li>
          <li><strong>Seguridad y pruebas:</strong> 0 secretos, 0 PII, 42 pruebas pytest en verde (88.4% cobertura).</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="footer">
    <span>Evidencia verificable: docs/calidad-modelos-psp-sello-e3.md y calidad/bitacora_capturas.jsonl</span>
    <span>08 / 10</span>
  </div>
</section>

<!-- SLIDE 9: DEMO EN VIVO -->
<section class="slide">
  <div class="topbar">
    <div class="brand-mini"><img src="{logo}" alt="Logo"><span>CITRO-DATA LAB COLIMA</span></div>
    <span class="pill terra">5:05 – 6:25 · DEMOSTRACIÓN EN VIVO (PLAN B LISTO)</span>
  </div>
  <div>
    <div class="kicker">Flujo operativo completo en tiempo real</div>
    <h2>De la captura ética al tablero interactivo en cuatro pasos.</h2>
    <div class="grid-4" style="margin-top:24px;">
      <div class="card accent-p">
        <div class="kpi-lbl">Paso 1 · Terminal</div>
        <div class="kpi-num">Ingesta</div>
        <div class="kpi-sub"><code>ejecutar_captura --modo diario</code> y puerta <code>puerta_calidad</code> con cuarentena automática.</div>
      </div>
      <div class="card accent-t">
        <div class="kpi-lbl">Paso 2 · Precios 2026</div>
        <div class="kpi-num terra">SARIMA</div>
        <div class="kpi-sub">Semáforo mensual, pico de marzo ($43.05) y choques reales de 2022/2024 preservados.</div>
      </div>
      <div class="card accent-c">
        <div class="kpi-lbl">Paso 3 · Mapas</div>
        <div class="kpi-num">Geo + PCA</div>
        <div class="kpi-sub">1,074 nodos en Mapa Colima y Biplot interactivo de los 4 microclimas municipales.</div>
      </div>
      <div class="card accent-b">
        <div class="kpi-lbl">Paso 4 · Auditoría</div>
        <div class="kpi-num">Linaje</div>
        <div class="kpi-sub">Rastreo de <code>ORO-SERIE-2022-02</code> a Bronce SHA-256 y tablero Sello TDL 6/6.</div>
      </div>
    </div>
    <div class="card" style="margin-top:18px; background:#EAF6F8; border-color:#AFE0E7;">
      <strong>Plan B obligatorio verificado:</strong> en caso de falla de red durante el Demo Day, se reproduce de inmediato <code>docs/E4/video_portafolio_2min.mp4</code> (120 segundos en 1080p con capturas reales del observatorio).
    </div>
  </div>
  <div class="footer">
    <span>Ejecución local: streamlit run tablero/app.py (http://localhost:8501)</span>
    <span>09 / 10</span>
  </div>
</section>

<!-- SLIDE 10: MODELO DE NEGOCIO Y CIERRE -->
<section class="slide dark">
  <div class="topbar">
    <div class="brand-mini"><img src="{logo}" alt="Logo"><span>CITRO-DATA LAB COLIMA</span></div>
    <span class="pill dark">6:25 – 7:00 · MODELO DE NEGOCIO Y CIERRE</span>
  </div>
  <div>
    <div class="kicker">Sostenibilidad económica comprobada</div>
    <h1>Costo MVP de <span>$0 MXN/mes</span>; punto de equilibrio en 1 empacadora.</h1>
    <div class="grid-3" style="margin-top:24px;">
      <div class="hero-stat">
        <div class="k">Plan Comunitario</div>
        <div class="v">$0 / mes</div>
        <div class="s">Tablero público abierto + dataset CC BY 4.0 para productores locales.</div>
      </div>
      <div class="hero-stat" style="border-color:#BC6C50; background:rgba(188,108,80,0.22);">
        <div class="k" style="color:#DDAD9C;">Plan Empacadora Pro</div>
        <div class="v">$2,500 / mes</div>
        <div class="s">Reporte semanal PDF, margen neto GDL/CDMX/MTY y alertas PC1. ROI 24x por camión.</div>
      </div>
      <div class="hero-stat">
        <div class="k">Plan DaaS / API</div>
        <div class="v">$6,500 / mes</div>
        <div class="s">Capa Oro diaria en Parquet con linaje SHA-256 y auditoría ISO/IEC 25012.</div>
      </div>
    </div>
    <p class="lead" style="margin-top:24px; font-size:17px;">
      Costo comercial escalado: <strong>$1,850 MXN/mes</strong>. Con 8 empacadoras Pro y 2 cuentas DaaS en Colima el observatorio proyecta <strong>$33,000 MXN/mes ($396,000 MXN/año)</strong> con más de 94% de margen de infraestructura.
    </p>
  </div>
  <div class="footer">
    <span>Repositorio público: https://github.com/NorbertoDaniel65/tdl-escareno-limon-colima (tag e4)</span>
    <span>10 / 10</span>
  </div>
</section>

<script>
  const slides = Array.from(document.querySelectorAll('.slide'));
  let idx = 0;
  document.addEventListener('keydown', (e) => {{
    if (e.key === 'ArrowRight' || e.key === 'PageDown') idx = Math.min(slides.length - 1, idx + 1);
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') idx = Math.max(0, idx - 1);
    else return;
    slides[idx].scrollIntoView({{ behavior: 'smooth' }});
  }});
</script>
</body>
</html>
"""

    html_out = E4_DIR / "Presentacion_DemoDay_CitroDataLab.html"
    pdf_out = E4_DIR / "Presentacion_DemoDay_CitroDataLab.pdf"
    html_out.write_text(html, encoding="utf-8")

    edge_candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    edge_exe = next((p for p in edge_candidates if Path(p).exists()), None)
    if not edge_exe:
        raise FileNotFoundError("No se encontró Microsoft Edge para compilar la presentación PDF.")

    subprocess.run(
        [
            edge_exe,
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_out.resolve()}",
            html_out.resolve().as_uri(),
        ],
        check=True,
    )
    shutil.copy2(pdf_out, ROOT_DIR.parent / "Presentacion_DemoDay_CitroDataLab.pdf")
    return html_out, pdf_out


if __name__ == "__main__":
    h_p, p_p = generar_presentacion_e4()
    print(f"[OK] Presentación HTML: {h_p} ({h_p.stat().st_size:,} bytes)")
    print(f"[OK] Presentación PDF:  {p_p} ({p_p.stat().st_size:,} bytes)")
