# Guion cronometrado del Pitch de 7 minutos y banco de preguntas cruzadas (Demo Day E4)

Presentador: Norberto Daniel Escareño Montaño (`23460323`)  
Observatorio: CITRO-DATA LAB COLIMA  
Tiempo estricto: 7:00 minutos de pitch y demo en vivo + 5:00 minutos de preguntas cruzadas  
Plan B obligatorio: `docs/E4/video_portafolio_2min.mp4` (y grabación completa `Flujo_Uso_Negocio_CitroDataLab.mp4`)

## 1. Estructura minuto a minuto (7 minutos exactos)

### 0:00 a 0:50 | Gancho de negocio y problema real (50 s)
* Diapositivas 1 y 2.
* Mensaje central: En el Valle de Tecomán y Armería, una diferencia de 3 a 6 pesos por kilo en un camión de 20 toneladas de limón mexicano son entre 60,000 y 120,000 pesos por embarque. En nuestra entrevista de campo de 22 minutos con un productor local confirmamos que hoy deciden cuándo cortar y a quién venderle por rumores de WhatsApp.
* Presentar CITRO-DATA LAB COLIMA: un observatorio abierto que responde las tres preguntas que hace cualquier cliente antes de pagar.

### 0:50 a 2:10 | Pregunta 1: ¿De dónde sacaste esos datos? (Ingeniería de Datos, 80 s)
* Diapositivas 3 y 4.
* Tres fuentes reales con ética y legalidad documentadas en `docs/etica-datos.md`: Open-Meteo / Copernicus ERA5-Land (`CC BY 4.0`, 60 meses diarios), SNIIM Secretaría de Economía (precios mayoristas de 4 plazas nacionales, Libre Uso MX) y OpenStreetMap + INEGI (`ODbL 1.0`, 10 polígonos municipales y `1,074` nodos agrologísticos en Colima).
* Explicar la arquitectura Medallion (Bronce inmutable con `SHA-256`, Plata con Puerta de Calidad Pandera y Cuarentena sin borrado silencioso: `11` registros tabulares + `90` nodos fuera de Colima retenidos, y Capa Oro con `100%` de linaje en `310/310` registros).
* Optimización medida en E3: aplicar el ganador del DOE (`4 hilos + pandera.pandas + Parquet ZSTD/Snappy`) aceleró el pipeline `12.15x` (`4,253 ms` a `350 ms`), redujo RAM en `84.84%` y disco en `87.31%`, con dataset publicado y Datasheet en `docs/E3/datasheet.md`.

### 2:10 a 3:55 | Pregunta 2: ¿Cómo sabes que es cierto? (Análisis Estadístico, 105 s)
* Diapositivas 5, 6 y 7.
* Hallazgo 1 (Series de tiempo E1): descomposición multiplicativa y selección por error en prueba 2025. Ganó `SARIMA(1,1,0)(1,1,0)_12` en escala logarítmica con `MAPE = 3.04%` (`MAE = $0.89 MXN/kg`), superando a Holt-Winters (`6.66%`), SES (`21.74%`) y Holt (`24.22%`), con ruido blanco aprobado (`Ljung-Box p = 0.777`). Proyección 2026: pico en marzo (`$43.05 MXN/kg`) y valle en agosto (`$18.97 MXN/kg`) con IC 95%.
* Hallazgo 2 (Diseño de experimentos E2): `84` corridas reales en entorno aislado (`2^3`, `2x3` y `2^4` vs `2^(4-1)` Resolución IV con `50%` de ahorro). Puerta 3 aprobada (Shapiro-Wilk `p = 0.403`, Levene `p = 0.767`, Durbin-Watson `2.03`) y confirmación `A+B+C+` dentro del IC 95% (`70.93 ms`).
* Hallazgo 3 (Multivariado E3): matriz de `8` variables independientes (`rank = 8`), Puerta 3 con Yeo-Johnson (`Q-Q Mahalanobis r = 0.9986`, curtosis Mardia `p = 0.178`), `PCA` explicando `79.39%` en 3 índices con nombre de negocio y `MANOVA` altamente significativo en los 4 municipios (`Wilks = 0.0706`) y en las 4 centrales de abasto (`Wilks = 0.0991`), evitando el `33.66%` de error Tipo I global de 8 ANOVAs separados.

### 3:55 a 5:05 | Pregunta 3: ¿Por qué debería confiar en tu sistema? (Calidad y Sello TDL, 70 s)
* Diapositiva 8.
* Operación real probada durante `567.88 horas` continuas (9 de noviembre al 3 de diciembre) en GitHub Actions: `100.0%` de disponibilidad en los últimos 14 días (`28/28` corridas exitosas tras cerrar `AUD-01`) y `99.86%` global.
* Calificaciones medidas: ISO/IEC 25010 (`95.38/100`), ISO/IEC 25012 (`97.58/100`), MoProSoft y CMMI en Nivel 3 Definido, `5/5` hallazgos de auditoría cerrados (`0` críticos abiertos), retrospectiva PSP (`27` sesiones, `13` defectos cerrados, Yield `100%` en E3) y **Sello TDL Certificado (`6/6` criterios)**.

### 5:05 a 6:25 | Demostración en vivo del observatorio (80 s)
* Mostrar terminal ejecutando captura o puerta de calidad (`python -m pipeline.puerta_calidad` y `python -m pipeline.verificar_e4`) y pasar de inmediato al navegador en `http://localhost:8501`:
  1. En `Resumen`: mostrar el Sello TDL `6/6`, pico de marzo (`$43.05`) y valle de agosto (`$18.97`).
  2. En `Precios 2026`: señalar la curva `SARIMA`, los triángulos de choques reales preservados y el semáforo mensual.
  3. En `Mapa Colima`: hacer zoom sobre Tecomán y Manzanillo mostrando las `1,074` ubicaciones reales.
  4. En `Mapa PCA`: mostrar el Biplot interactivo con los centroides de los 4 municipios.
  5. En `Linaje`: abrir `ORO-SERIE-2022-02` para enseñar su archivo Bronce y hash `SHA-256`.
* Si falla la red o el servidor local, activar de inmediato el Plan B reproduciendo `docs/E4/video_portafolio_2min.mp4`.

### 6:25 a 7:00 | Modelo de negocio y cierre (35 s)
* Diapositiva 9 y 10.
* Infraestructura MVP a `$0 MXN/mes` (y `$1,850 MXN/mes` en servidor comercial dedicado). Tablero comunitario gratuito + Plan Empacadora Pro a `$2,500 MXN/mes` + DaaS a `$6,500 MXN/mes`. Con un solo cliente Pro se cubre el costo de operación y la empacadora recupera hasta `24x` su inversión con un solo embarque de 20 toneladas mejor negociado.

## 2. Preparación para los 5 minutos de preguntas cruzadas

1. ¿Por qué no eliminaron los atípicos de febrero y marzo de 2022?  
   Porque corresponden a una crisis real de escasez invernal (`$46.63 MXN/kg` en origen). Borrarlos suavizaría artificialmente el pico de primavera que el productor necesita prever. Por eso los conservamos con etiqueta explícita y usamos transformación logarítmica en `SARIMA`.
2. ¿Cómo aseguraron cero datos personales al usar OpenStreetMap?  
   Aplicamos una lista blanca de campos en `extractores/geoespacial_osm.py` (solo coordenadas, categoría agrologística y nombre público del establecimiento) junto con un filtro regex que descarta teléfonos, correos y nombres personales antes de guardar en Capa Bronce, verificado en `pytest`.
3. ¿Por qué el `Q-Q` de Mahalanobis en escala cruda no era normal y cómo pasaron la Puerta 3?  
   Porque en Colima llueve `0 mm` varios meses de estiaje y cientos de milímetros en huracanes de verano, generando asimetría natural. Aplicamos transformación Yeo-Johnson (alcanzando normalidad en curtosis de Mardia `p = 0.178` y `r = 0.9986` en el Q-Q) y confirmamos el MANOVA con Traza de Pillai y `1,000` permutaciones no paramétricas (`p = 0.000999`).
4. ¿Cuál fue el fallo más costoso en producción y qué cambió?  
   Los errores `ReadTimeout` y `HTTP 5xx/429` de `api.open-meteo.com` el 12, 17 y 18 de noviembre (`Defectos #5 y #8`). Corregimos `extractores/base.py` para atrapar excepciones de red, registrar el código HTTP y aplicar espera exponencial; desde el 19 de noviembre van 28 de 28 operaciones sin un solo fallo.
5. ¿Cómo puede un tercero reproducir exactamente sus resultados hoy?  
   Clonando el repositorio en el tag `e4`, instalando `requirements.txt` y ejecutando los cinco verificadores deterministas (`verificar_e0.py` a `verificar_e4.py`) y `pytest -v`. Todas las semillas aleatorias están fijadas en `23460323`.
