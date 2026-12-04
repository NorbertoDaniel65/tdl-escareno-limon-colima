# Entrega E4 · CITRO-DATA LAB COLIMA (Demo Day y Reporte Final)

Equipo: Norberto Daniel Escareño Montaño (`No. Control: 23460323`, `@NorbertoDaniel65`, modalidad individual)  
Etiqueta: `e4`  
Repositorio: [`https://github.com/NorbertoDaniel65/tdl-escareno-limon-colima`](https://github.com/NorbertoDaniel65/tdl-escareno-limon-colima)  
Tablero: `streamlit run tablero/app.py`  
Estado Sello TDL: **Certificado (`6/6` criterios cumplidos al cierre de E4)**

## Resumen en tres líneas

Con la Entrega **E4** concluye el ciclo integral del observatorio **CITRO-DATA LAB COLIMA** tras `567.88 horas` de captura automatizada en GitHub Actions (`100.0%` de disponibilidad en los últimos 14 días, `99.86%` global) y `42` pruebas automáticas en verde. Se entregan el **Reporte Técnico Final (`docs/reporte-final.pdf`)**, el **Reporte de Inteligencia de 2 páginas para el cliente (`docs/E4/reporte-inteligencia-cliente.pdf`)**, la **Presentación y Guion del Pitch de 7 minutos**, la **Relatoría Final E0–E4 (`docs/relatoria-final.md`)**, el **Modelo de Negocio y Sostenibilidad (`docs/E4/modelo-negocio.md`)** y el **Video de Portafolio de 2 minutos (`docs/E4/video_portafolio_2min.mp4`)** como Plan B verificado. Un tercero puede clonar el repositorio en el tag `e4`, ejecutar el pipeline completo y reproducir exactamente cada cifra con `0` secretos expuestos y `0` datos personales.

---

## Tabla de evidencias por criterio de la rúbrica E4 (una calificación para las tres materias)

| Criterio de la rúbrica E4 (Puntos) | Evidencia directa en el repositorio | Nota de cumplimiento |
| :--- | :--- | :--- |
| **1. Pitch de 7 minutos (20 pts)** | • Presentación visual: [`docs/E4/Presentacion_DemoDay_CitroDataLab.html`](Presentacion_DemoDay_CitroDataLab.html) y [`docs/E4/Presentacion_DemoDay_CitroDataLab.pdf`](Presentacion_DemoDay_CitroDataLab.pdf)<br>• Guion cronometrado: [`docs/E4/guion_pitch_7min.md`](guion_pitch_7min.md) | Estructurado exactamente en 7:00 minutos alrededor de las tres preguntas del cliente (de dónde salen los datos, cómo sabemos que es cierto y por qué confiar en el sistema), respaldado con cifras verificadas de E1, E2 y E3. |
| **2. Demo en vivo + Plan B (20 pts)** | • Aplicación en vivo: [`tablero/app.py`](../../tablero/app.py)<br>• Pipeline reproducible: [`pipeline/puerta_calidad.py`](../../pipeline/puerta_calidad.py) y [`pipeline/verificar_e4.py`](../../pipeline/verificar_e4.py)<br>• Video de 2 minutos (Plan B y portafolio): [`docs/E4/video_portafolio_2min.mp4`](video_portafolio_2min.mp4) | Demostración en vivo del flujo completo (captura, puerta de calidad, actualización de Capa Oro y 7 pestañas del tablero) respaldada por el video MP4 de 2 minutos en alta definición (1080p) grabado con capturas reales del tablero y gráficas HD. |
| **3. Reporte de inteligencia de 2 páginas para el cliente (20 pts)** | • PDF de 2 páginas: [`docs/E4/reporte-inteligencia-cliente.pdf`](reporte-inteligencia-cliente.pdf)<br>• Versión Markdown: [`docs/E4/reporte-inteligencia-cliente.md`](reporte-inteligencia-cliente.md) | Resume los tres hallazgos principales (pronóstico `SARIMA 2026` con IC 95%, mapa logístico y `MANOVA` de 4 mercados, y perfiles climáticos `PCA/MANOVA`) en lenguaje directo para empacadoras y productores, declarando honestamente los márgenes de incertidumbre. |
| **4. Reporte técnico final y relatoría final (20 pts)** | • Reporte Técnico Final PDF (molde TecNM): [`docs/reporte-final.pdf`](../reporte-final.pdf)<br>• Relatoría final E0–E4: [`docs/relatoria-final.md`](../relatoria-final.md)<br>• Resumen de cierre JSON: [`data/oro/resumen_cierre_e4.json`](../../data/oro/resumen_cierre_e4.json) | Documentación integral de arquitectura, fuentes, limpieza, series de tiempo, experimento `2^3`, análisis multivariado, normas ISO `25010/25012`, auditoría cerrada, MoProSoft/CMMI, PSP (`27` sesiones, `56.0 h`, `13` defectos cerrados) y guía paso a paso para que cualquier tercero opere el observatorio. |
| **5. Preguntas cruzadas (10 pts)** | • Banco técnico de respuestas: [`docs/E4/guion_pitch_7min.md`](guion_pitch_7min.md) (Sección 2)<br>• Evidencias trazables: [`docs/E0/ENTREGA.md`](../E0/ENTREGA.md) a [`docs/E3/ENTREGA.md`](../E3/ENTREGA.md) | Defensa individual completa sobre ingeniería de datos, estadística y calidad, respaldada por el desarrollo íntegro en modalidad individual y trazabilidad completa en commits. |
| **6. Modelo de negocio (10 pts)** | • Análisis financiero y comercial: [`docs/E4/modelo-negocio.md`](modelo-negocio.md)<br>• Resumen cuantitativo: [`data/oro/resumen_cierre_e4.json`](../../data/oro/resumen_cierre_e4.json) | Define cliente objetivo (empacadoras de Tecomán/Armería, asociaciones y comercializadoras), precios (`$0` comunitario, `$2,500 MXN/mes` Pro, `$6,500 MXN/mes` DaaS), costos reales (`$0` MVP y `$1,850 MXN/mes` escalado), punto de equilibrio en 1 cliente y ROI de `24x` por camión. |
| **Bono: Sello TDL obtenido (+5 pts)** | • Evaluación oficial: [`data/oro/sello_tdl_evaluacion_e3.csv`](../../data/oro/sello_tdl_evaluacion_e3.csv), [`data/oro/resumen_cierre_e4.json`](../../data/oro/resumen_cierre_e4.json) y [`docs/calidad-modelos-psp-sello-e3.md`](../calidad-modelos-psp-sello-e3.md) | **6 / 6 criterios acreditados al 3 de diciembre de 2026:** Disponibilidad 14d **`100.0%`** (`28/28` ops), Completitud Oro **`100.0%`**, Cobertura `pytest` **`88.4%`**, **`0`** secretos expuestos, **`0`** hallazgos críticos abiertos y **`100%`** reproducibilidad determinista. |
| **Validación con actor del sector (referencia bono cliente)** | • Entrevista de campo documentada (22 min): [`docs/E0/propuesta.md`](../E0/propuesta.md) (Sección 2) | Entrevista semiestructurada real con productor y encargado de comercialización del corredor Tecomán–Colima (anonimizada conforme a LFPDPPP) que validó la disposición de pago y el impacto de `$60,000–$120,000 MXN` por camión. |

---

## Issues de entregas anteriores

* Issues abiertos por docentes en GitHub: `0` al cierre de `e4`.
* Hallazgos de auditoría interna (`AUD-01` a `AUD-05`): `5 / 5` cerrados y verificados desde `e3`, con `0` regresiones en las `42` pruebas automatizadas.

## Instrucciones de reproducción completa para un tercero

```bash
git clone https://github.com/NorbertoDaniel65/tdl-escareno-limon-colima.git
cd tdl-escareno-limon-colima
git checkout e4
pip install -r requirements.txt

# Verificar las 5 entregas de forma determinista
python -m pipeline.verificar_e0
python -m pipeline.verificar_e1
python -m pipeline.verificar_e2
python -m pipeline.verificar_e3
python -m pipeline.verificar_e4

# Ejecutar suite completa de pruebas automatizadas
pytest -v

# Lanzar el observatorio interactivo en el navegador
streamlit run tablero/app.py
```
