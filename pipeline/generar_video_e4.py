"""
Generador del Video de Portafolio de 2 Minutos (120 s exactos, 1280x720, H.264)
y Plan B Oficial para el Demo Day de la Entrega E4:
  - docs/E4/video_portafolio_2min.mp4
  - copia en scratch/Video_Portafolio_2min_CitroDataLab.mp4

Usa únicamente PIL + NumPy + imageio_ffmpeg (sin dependencias externas frágiles),
con la paleta oficial de Colima (#304C53, #BC6C50, #DDAD9C, #5A2F25, #AFE0E7),
el logotipo del observatorio y las figuras reales HD del repositorio.

Autor: Norberto Daniel Escareño Montaño (23460323)
"""

from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT_DIR = Path(__file__).resolve().parents[1]
ORO_DIR = ROOT_DIR / "data" / "oro"
E4_DIR = ROOT_DIR / "docs" / "E4"

W, H = 1280, 720
FPS = 20

PETROL = (48, 76, 83)
PETROL_OSC = (34, 56, 62)
TERRACOTA = (188, 108, 80)
ARENA = (221, 173, 156)
CACAO = (90, 47, 37)
BRISA = (175, 224, 231)
LIENZO = (250, 247, 245)
BLANCO = (255, 255, 255)
TEXTO = (36, 53, 58)
SUAVE = (90, 109, 114)


def _cargar_fuente(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidatas = (
        [r"C:\Windows\Fonts\arialbd.ttf", r"C:\Windows\Fonts\segoeuib.ttf"]
        if bold
        else [r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\segoeui.ttf"]
    )
    for c in candidatas:
        if Path(c).exists():
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


def _wrap_text(draw: ImageDraw.ImageDraw, text: str, font, max_w: int) -> list[str]:
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = f"{cur} {w}".strip()
        if draw.textlength(test, font=font) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _pegar_imagen_ajustada(canvas: Image.Image, img_path: Path, box: tuple[int, int, int, int]) -> None:
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle([x0 - 8, y0 - 8, x1 + 8, y1 + 8], radius=16, fill=BLANCO, outline=(224, 212, 205), width=2)
    im = Image.open(img_path).convert("RGBA")
    ratio = min(bw / im.width, bh / im.height)
    nw, nh = max(1, int(im.width * ratio)), max(1, int(im.height * ratio))
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    px = x0 + (bw - nw) // 2
    py = y0 + (bh - nh) // 2
    canvas.paste(im, (px, py), im)


def _crear_escena(
    idx: int,
    total: int,
    kicker: str,
    titulo: str,
    cuerpo: str,
    badges: list[tuple[str, str]],
    imagen: Path | None,
    oscuro: bool = False,
    logo_img: Image.Image | None = None,
) -> Image.Image:
    bg = PETROL_OSC if oscuro else LIENZO
    canvas = Image.new("RGB", (W, H), bg)
    draw = ImageDraw.Draw(canvas)

    f_brand = _cargar_fuente(17, bold=True)
    f_kicker = _cargar_fuente(15, bold=True)
    f_titulo = _cargar_fuente(34 if not oscuro else 44, bold=True)
    f_cuerpo = _cargar_fuente(20 if oscuro else 18, bold=False)
    f_badge_v = _cargar_fuente(26, bold=True)
    f_badge_k = _cargar_fuente(13, bold=True)
    f_foot = _cargar_fuente(14, bold=False)

    # Barra superior
    if logo_img is not None:
        canvas.paste(logo_img, (48, 28), logo_img)
    draw.text((98, 36), "CITRO-DATA LAB COLIMA", font=f_brand, fill=BRISA if oscuro else PETROL)
    tag_txt = f"SELLO TDL 6/6  |  ESCENA {idx}/{total}"
    tw = draw.textlength(tag_txt, font=f_badge_k)
    draw.rounded_rectangle([W - 56 - tw - 24, 30, W - 56, 62], radius=16, fill=TERRACOTA if not oscuro else (64, 102, 112))
    draw.text((W - 56 - tw - 12, 38), tag_txt, font=f_badge_k, fill=BLANCO if not oscuro else BRISA)

    if oscuro:
        draw.rectangle([52, 115, 112, 121], fill=TERRACOTA)
        draw.text((52, 134), kicker.upper(), font=f_kicker, fill=ARENA)
        y_t = 166
        for line in _wrap_text(draw, titulo, f_titulo, W - 120):
            draw.text((52, y_t), line, font=f_titulo, fill=BRISA if "cuándo" in line or "$0" in line else BLANCO)
            y_t += 52
        y_c = y_t + 14
        for line in _wrap_text(draw, cuerpo, f_cuerpo, W - 180):
            draw.text((52, y_c), line, font=f_cuerpo, fill=(228, 240, 242))
            y_c += 30

        # Tarjetas inferiores
        n_b = len(badges)
        gap = 18
        cw = (W - 104 - gap * (n_b - 1)) // n_b
        by0 = 460
        for i, (bk, bv) in enumerate(badges):
            bx0 = 52 + i * (cw + gap)
            draw.rounded_rectangle([bx0, by0, bx0 + cw, by0 + 135], radius=16, fill=(38, 63, 70), outline=(92, 140, 150), width=2)
            draw.text((bx0 + 18, by0 + 20), bk.upper(), font=f_badge_k, fill=BRISA)
            draw.text((bx0 + 18, by0 + 54), bv, font=f_badge_v, fill=BLANCO)
    else:
        draw.text((52, 86), kicker.upper(), font=f_kicker, fill=TERRACOTA)
        y_t = 112
        for line in _wrap_text(draw, titulo, f_titulo, W - 110):
            draw.text((52, y_t), line, font=f_titulo, fill=PETROL)
            y_t += 40

        if imagen is not None and imagen.exists():
            # Izquierda imagen grande, derecha tarjetas y texto explicativo
            _pegar_imagen_ajustada(canvas, imagen, (58, 204, 822, 622))
            rx0 = 852
            rw = W - rx0 - 52
            draw.rounded_rectangle([rx0, 196, rx0 + rw, 630], radius=18, fill=BLANCO, outline=(228, 218, 212), width=2)
            draw.rectangle([rx0, 196, rx0 + rw, 203], fill=TERRACOTA)
            yc = 222
            for line in _wrap_text(draw, cuerpo, f_cuerpo, rw - 36):
                draw.text((rx0 + 18, yc), line, font=f_cuerpo, fill=TEXTO)
                yc += 26
            yb = max(yc + 18, 410)
            for bk, bv in badges:
                if yb + 76 <= 618:
                    draw.rounded_rectangle([rx0 + 18, yb, rx0 + rw - 18, yb + 74], radius=12, fill=(244, 239, 236))
                    draw.text((rx0 + 30, yb + 12), bk.upper(), font=f_badge_k, fill=SUAVE)
                    draw.text((rx0 + 30, yb + 34), bv, font=f_badge_v, fill=PETROL)
                    yb += 84
        else:
            yc = 205
            for line in _wrap_text(draw, cuerpo, f_cuerpo, W - 120):
                draw.text((52, yc), line, font=f_cuerpo, fill=TEXTO)
                yc += 30
            n_b = len(badges)
            gap = 20
            cw = (W - 104 - gap * (n_b - 1)) // n_b
            by0 = 370
            for i, (bk, bv) in enumerate(badges):
                bx0 = 52 + i * (cw + gap)
                draw.rounded_rectangle([bx0, by0, bx0 + cw, by0 + 185], radius=16, fill=BLANCO, outline=(228, 218, 212), width=2)
                draw.rectangle([bx0, by0, bx0 + cw, by0 + 7], fill=TERRACOTA if i % 2 == 0 else PETROL)
                draw.text((bx0 + 20, by0 + 28), bk.upper(), font=f_badge_k, fill=SUAVE)
                draw.text((bx0 + 20, by0 + 70), bv, font=f_badge_v, fill=PETROL)

    # Pie institucional
    draw.text(
        (52, H - 46),
        "Norberto Daniel Escareño Montaño (23460323) | TecNM Campus Colima | github.com/NorbertoDaniel65/tdl-escareno-limon-colima (tag e4)",
        font=f_foot,
        fill=(190, 214, 220) if oscuro else SUAVE,
    )
    return canvas


def generar_video_portafolio_2min() -> Path:
    E4_DIR.mkdir(parents=True, exist_ok=True)
    res = json.loads((ORO_DIR / "resumen_cierre_e4.json").read_text(encoding="utf-8"))
    op = res["operacion_acumulada_e0_e4"]
    h1 = res["hallazgos_principales"]["hallazgo_1_pronostico_sarima"]
    h2 = res["hallazgos_principales"]["hallazgo_2_ingenieria_doe_y_optimizacion"]
    h3 = res["hallazgos_principales"]["hallazgo_3_multivariado_pca_manova"]

    logo_p = ROOT_DIR / "tablero" / "assets" / "logo_citrodata.png"
    logo_im = Image.open(logo_p).convert("RGBA").resize((38, 38), Image.Resampling.LANCZOS) if logo_p.exists() else None

    # Buscar captura reciente del tablero rediseñado si existe en artifacts, o usar fig1 de E2
    fig_e1 = ROOT_DIR / "docs" / "E1" / "figuras" / "fig5_pronostico_final_ic95_residuos.png"
    fig_e2_geo = ROOT_DIR / "docs" / "E2" / "figuras" / "fig1_mapa_geoespacial_colima_e2.png"
    fig_e2_doe = ROOT_DIR / "docs" / "E2" / "figuras" / "fig3_doe_factorial_2_3_efectos_pareto.png"
    fig_e3_pca = ROOT_DIR / "docs" / "E3" / "figuras" / "fig2_pca_sedimentacion_y_biplot_municipios_e3.png"
    fig_e3_opt = ROOT_DIR / "docs" / "E3" / "figuras" / "fig4_optimizacion_pipeline_antes_despues_e3.png"
    fig_e3_sello = ROOT_DIR / "docs" / "E3" / "figuras" / "fig5_retrospectiva_psp_modelos_y_sello_tdl_e3.png"

    # 8 escenas x 15 segundos = exactamente 120 segundos (2:00 min)
    especs = [
        (
            "Video de portafolio (2:00 min) | Proyecto Integrador Trusted Data Lab",
            "CITRO-DATA LAB COLIMA: decide cuándo cortar y dónde vender tu limón.",
            "Observatorio automatizado de datos abiertos para empacadoras y productores de limón mexicano #5 en Tecomán, Armería, Manzanillo y Colima. Un margen de $3 a $6 MXN/kg representa hasta $120,000 MXN por camión de 20 toneladas.",
            [("Precisión SARIMA", f"{100 - h1['mape_prueba_2025_pct']:.1f}%"), ("Speedup Parquet", f"{h2['speedup_produccion_e3']}x"), ("Varianza PCA", f"{h3['varianza_3pc_pct']}%"), ("Sello TDL", "6 / 6")],
            None,
            True,
        ),
        (
            "Pregunta 1 | ¿De dónde salen los datos? (Ingeniería de Datos)",
            "Tres fuentes abiertas auditadas, 1,074 nodos en Colima y 100% de linaje",
            "Integramos 60 meses de clima (Open-Meteo CC BY 4.0), 60 meses de precios oficiales (SNIIM) y 1,074 ubicaciones agrologísticas reales (OSM/INEGI ODbL 1.0). La Puerta de Calidad Pandera detuvo 101 registros en cuarentena sin borrado silencioso y con 0 datos personales.",
            [("Nodos validados", "1,074 en Colima"), ("Linaje Capa Oro", "310 / 310 (100%)")],
            fig_e2_geo,
            False,
        ),
        (
            "Pregunta 2 | Hallazgo 1: Pronóstico de precios mayoristas 2026",
            "SARIMA acierta con 3.04% de error y marca el pico en marzo ($43.05)",
            "Entre cuatro modelos evaluados en prueba 2025 ganó SARIMA logarítmico (MAPE 3.04%, residuos ruido blanco Ljung-Box p=0.777). Anticipa ventana alta enero-abril (pico marzo $43.05) y valle de verano en agosto ($18.97) con banda al 95%.",
            [("Pico marzo 2026", f"${h1['pico_2026_mxn_kg']:.2f} MXN/kg"), ("Valle agosto 2026", f"${h1['valle_2026_mxn_kg']:.2f} MXN/kg")],
            fig_e1,
            False,
        ),
        (
            "Pregunta 2 | Hallazgo 2: Experimento factorial 2^3 y optimización",
            "84 corridas locales demuestran qué factores aceleran el pipeline",
            "El experimento factorial 2^3 (R2 = 0.9981, Puerta 3 aprobada) probó que Apache Parquet y la validación vectorizada Pandera generan la mayor ganancia de velocidad, confirmada en n=5 corridas dentro del IC 95%.",
            [("Óptimo confirmado", "A+B+C+ (70.9 ms)"), ("Fraccionado 2^(4-1)", "50% ahorro corridas")],
            fig_e2_doe,
            False,
        ),
        (
            "Ingeniería E3 | Optimización medida en producción y Datasheet CC BY 4.0",
            "12.15x más rápido, 84.8% menos RAM y 87.3% menos espacio en disco",
            "Al migrar la Capa Oro a 4 hilos + pandera.pandas + Parquet ZSTD, la latencia cayó de 4,253 ms a 350 ms con 0% de errores. El dataset curado (240x64, 0 nulos) quedó publicado bajo CC BY 4.0 con su Datasheet completo.",
            [("Tiempo total", "-91.77% (12.15x)"), ("Disco Parquet ZSTD", "-87.31% (7.88x)")],
            fig_e3_opt,
            False,
        ),
        (
            "Pregunta 2 | Hallazgo 3: Mapa Multivariado (PCA y MANOVA)",
            "Cuatro microclimas distintos en Colima y cuatro plazas diferenciadas",
            "Tres componentes principales explican 79.39% del clima estatal (Estrés Termo-Evaporativo, Humedad Pluvial y Viento Costero). MANOVA confirmó diferencias entre municipios (Wilks 0.0706) y mercados (Wilks 0.0991) evitando el 33.66% de error de 8 ANOVAs.",
            [("Q-Q Mahalanobis", f"r = {h3['qq_mahalanobis_r_yeo_johnson']:.4f}"), ("MANOVA Wilks", "0.0706 (p < 1e-114)")],
            fig_e3_pca,
            False,
        ),
        (
            "Pregunta 3 | ¿Por qué confiar en el sistema? (Calidad y Sello TDL)",
            "567.88 horas de operación continua y Sello TDL Certificado (6 de 6)",
            "El observatorio suma 100.0% de disponibilidad en los últimos 14 días (28/28 capturas exitosas), ISO 25010 (95.4), ISO 25012 (97.6), 5/5 hallazgos de auditoría cerrados, MoProSoft/CMMI Nivel 3, 27 sesiones PSP (Yield 100% en E3) y 0 secretos expuestos.",
            [("Disponibilidad 14d", "100.0% (28/28)"), ("Pruebas pytest", "42/42 (88.4% cov)")],
            fig_e3_sello,
            False,
        ),
        (
            "Modelo de negocio y sostenibilidad | Listo para operar hoy",
            "Costo MVP de $0 MXN/mes; equilibrio desde el primer cliente Pro.",
            "Tablero comunitario gratuito para productores locales, Plan Empacadora Pro ($2,500 MXN/mes con reporte semanal y alertas PC1, ROI 24x por camión) y Datos como Servicio ($6,500 MXN/mes). Código, datos y reproducibilidad abiertos en GitHub tag e4.",
            [("Costo MVP", "$0 MXN/mes"), ("Plan Empacadora", "$2,500 / mes"), ("Costo escalado", "$1,850 / mes"), ("ROI cliente", "24x / camión")],
            None,
            True,
        ),
    ]

    slides_rgb = [
        np.asarray(_crear_escena(i + 1, len(especs), *esp, logo_img=logo_im), dtype=np.uint8)
        for i, esp in enumerate(especs)
    ]

    video_out = E4_DIR / "video_portafolio_2min.mp4"
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()

    # 8 escenas x 15 s = 120 s exactos (2400 frames a 20 fps), con transición cross-fade de 0.6 s (12 frames)
    frames_por_escena = 15 * FPS
    fade_frames = 12
    total_frames = len(slides_rgb) * frames_por_escena

    cmd = [
        ffmpeg_exe,
        "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{W}x{H}",
        "-pix_fmt", "rgb24",
        "-r", str(FPS),
        "-i", "-",
        "-an",
        "-vcodec", "libx264",
        "-preset", "fast",
        "-crf", "23",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(video_out),
    ]

    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    assert proc.stdin is not None

    frame_global = 0
    for s_idx, cur_arr in enumerate(slides_rgb):
        next_arr = slides_rgb[s_idx + 1] if s_idx + 1 < len(slides_rgb) else None
        for f_in in range(frames_por_escena):
            if next_arr is not None and f_in >= frames_por_escena - fade_frames:
                alpha = (f_in - (frames_por_escena - fade_frames) + 1) / float(fade_frames + 1)
                frame = (cur_arr.astype(np.float32) * (1.0 - alpha) + next_arr.astype(np.float32) * alpha).astype(np.uint8)
            else:
                frame = cur_arr.copy()

            # Barra de progreso sutil en el borde inferior (6 px)
            prog_w = int((frame_global + 1) / total_frames * W)
            frame[H - 6 : H, :, :] = (220, 212, 206)
            frame[H - 6 : H, :prog_w, :] = TERRACOTA

            proc.stdin.write(frame.tobytes())
            frame_global += 1

    proc.stdin.close()
    ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg falló al codificar el video (código {ret}).")

    shutil.copy2(video_out, ROOT_DIR.parent / "Video_Portafolio_2min_CitroDataLab.mp4")
    return video_out


if __name__ == "__main__":
    v_path = generar_video_portafolio_2min()
    print(f"[OK] Video de 2 minutos generado: {v_path} ({v_path.stat().st_size:,} bytes)")
