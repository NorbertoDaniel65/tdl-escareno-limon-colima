# Relatoría final del proyecto: CITRO-DATA LAB COLIMA (E0 a E4)

Autor: Norberto Daniel Escareño Montaño (No. Control: 23460323, `@NorbertoDaniel65`, modalidad individual)  
Periodo completo: 2 de noviembre al 3 de diciembre de 2026  
Repositorio: `https://github.com/NorbertoDaniel65/tdl-escareno-limon-colima`  
Etiquetas publicadas: `e0`, `e1`, `e2`, `e3`, `e4`

## 1. Historia completa del observatorio (de E0 a E4)

El proyecto comenzó el 2 de noviembre de 2026 con un problema concreto del sector citrícola en Colima. Al entrevistar durante 22 minutos a un productor y encargado de comercialización del corredor Tecomán y Colima, quedó claro que gran parte de las ventas en báscula se negocian con mensajes de WhatsApp y referencias informales de intermediarios. Como un cambio de 3 a 6 pesos por kilogramo en un camión de 20 toneladas representa entre 60,000 y 120,000 pesos, decidí construir un observatorio automatizado que reuniera clima histórico, precios oficiales mayoristas e infraestructura logística del estado.

Durante cinco semanas el sistema creció etapa por etapa sobre un mismo repositorio sin desechar código anterior:

| Etapa | Fechas | Sesiones PSP | Horas netas | Defectos cerrados | Logro principal verificado |
| :--- | :--- | :---: | :---: | :---: | :--- |
| E0. Arranque | 2 al 9 nov | 6 | 10.67 h | 4 (`#1` a `#4`) | Entrevista de campo, extractor ético en GitHub Actions y serie histórica de 60 meses en Capa Bronce. |
| E1. Datos de confianza | 10 al 13 nov | 5 | 10.17 h | 3 (`#5` a `#7`) | Puerta de calidad con Pandera (`11` registros en cuarentena), Capa Plata/Oro y pronóstico `SARIMA` (`MAPE 3.04%`). |
| E2. Experimento y auditoría | 18 al 22 nov | 5 | 10.83 h | 3 (`#8` a `#10`) | Fuente geoespacial OSM/INEGI (`1,074` nodos válidos + `90` en cuarentena), `100%` de linaje, DOE factorial `2^3` e ISO `25010/25012`. |
| E3. Mapa multivariado y sello | 23 al 27 nov | 6 | 13.75 h | 3 (`#11` a `#13`) | Optimización a Parquet (`12.15x` más rápido), Datasheet `CC BY 4.0`, PCA + MANOVA, cierre de auditoría y Sello TDL (`6/6`). |
| E4. Demo Day y cierre | 30 nov al 3 dic | 5 | 10.58 h | 0 | Pitch de 7 min, reporte de inteligencia para cliente, reporte técnico final, modelo de negocio y video de 2 min. |
| Total acumulado | 2 nov al 3 dic | 27 | 56.00 h | 13 (`100%` cerrados) | Observatorio en operación continua durante `567.88 horas` (`46` corridas exitosas, `100.0%` en los últimos 14 días). |

## 2. Decisiones técnicas que definieron el sistema

A lo largo del desarrollo descarté varias rutas cómodas pero frágiles. La primera decisión fue conservar los picos extremos de precio de febrero y marzo de 2022 (`$46.63 MXN/kg` en origen Colima) y de febrero de 2024 en lugar de borrarlos con un filtro IQR. Aunque los detectores estadísticos los marcaban como atípicos, correspondían a episodios reales de escasez invernal en el Pacífico. Etiquetarlos con `es_choque_legitimo_dominio = True` permitió que el modelo `SARIMA(1,1,0)(1,1,0)_12` en escala logarítmica conservara la estacionalidad real y cerrara con `MAPE = 3.04%` sobre los 12 meses de prueba de 2025.

La segunda decisión fue elegir datos geoespaciales de OpenStreetMap e INEGI como fuente especializada en E2, descartando redes sociales como Mastodon o Reddit. En la venta de limón, saber dónde están las huertas, los empaques y a cuántos kilómetros se ubica cada municipio del Puerto de Manzanillo y de la Autopista 54D tiene relación directa con el costo de flete y el margen comercial. También evitó cualquier exposición de datos personales conforme a la LFPDPPP.

La tercera decisión ocurrió en E3 al construir la matriz multivariada y la optimización del pipeline. En la revisión de diseño retiré la variable `deficit_hidrico_acum_mm` del vector de entrada porque al ser la resta exacta de precipitación menos evapotranspiración volvía singular la matriz de covarianzas (`Defecto #11`). Con las 8 variables continuas linealmente independientes apliqué la transformación Yeo-Johnson (Puerta 3) y respaldé el MANOVA con la Traza de Pillai y una prueba de 1,000 permutaciones. En paralelo, adopté el ganador del DOE `2^3` (`4 hilos + pandera.pandas + Parquet ZSTD/Snappy`) manteniendo un espejo CSV para inspección directa en GitHub.

## 3. Incidentes reales y evolución en calidad (PSP)

El repositorio registra 13 defectos reales desde el arranque hasta el cierre, todos cerrados con pruebas de regresión. Los más instructivos surgieron en producción real:

1. Fallos de red en GitHub Actions (`Defectos #5 y #8`): el 12 de noviembre un `ReadTimeout` de `api.open-meteo.com` detuvo la corrida porque el ciclo de reintentos solo atrapaba códigos HTTP y no excepciones de red. Los días 17 y 18 de noviembre el mismo servidor devolvió errores `5xx/429` y el extractor reportó `ultimo_error=None`. Tras corregir `extractores/base.py` con manejo de excepciones, registro explícito del código HTTP y backoff exponencial, las 28 operaciones de los últimos 14 días (19 de noviembre al 3 de diciembre) cerraron con `100.0%` de éxito.
2. Centroide oceánico de Tecomán (`Defecto #9`): el polígono administrativo oficial de Tecomán (`06009`) en OpenStreetMap incluye el archipiélago de Revillagigedo. Al calcular distancias sin filtrar islas, Tecomán aparecía a `81.4 km` del Puerto de Manzanillo en lugar de los `54.1 km` reales. La corrección en `pipeline/geoespacial_e2.py` seleccionó el polígono continental de mayor superficie proyectado en `EPSG:32613`.
3. Prevención temprana en E3 (`Defectos #11, #12 y #13`): durante la cuarta semana revisé los scripts y el tablero antes de ejecutar pruebas finales. Así atrapé la colinealidad matricial, un formato inválido (`$%.2f`) en un tooltip de Vega-Lite y el `FutureWarning` de Pandera (`AUD-05`). El rendimiento de revisión temprana (Yield) subió de `0%` en E1 a `100%` en E3, y el tiempo medio por defecto bajó de `16.0` a `10.67` minutos.

## 4. Reflexión final sobre las tres materias

### Ingeniería de Datos

Construir un flujo de datos que corre solo durante casi cuatro semanas cambia la forma de programar. En clase un script que lee un CSV local parece suficiente, pero en operación diaria aparecen tiempos de espera en APIs, diferencias de zona horaria entre UTC y Colima, cambios de versión en librerías como Pandera y geometrías inesperadas en mapas reales. La arquitectura por capas (Bronce, Plata, Oro y Cuarentena) y el linaje por registro con `SHA-256` resolvieron el problema de trazabilidad: hoy cualquier fila de la Capa Oro se puede rastrear hasta su archivo crudo original. Además, aplicar el resultado experimental de E2 al código real de E3 redujo el tiempo total del pipeline de `4,253.18 ms` a `349.93 ms` (`12.15x` más rápido) y recortó el disco en `87.31%` usando Apache Parquet ZSTD.

### Análisis Estadístico para Ciencia de Datos

Las tres unidades estadísticas del curso formaron una secuencia lógica sobre los mismos datos del limón colimense. En series de tiempo comprobé que elegir un modelo por su error fuera de muestra (`MAPE 3.04%` de `SARIMA` frente a `6.66%` de `Holt-Winters` y `21.74%` de `SES`) y revisar los residuos con Ljung-Box (`p = 0.777`) da mucha más solidez que ajustar una curva a ojo. En diseño de experimentos verifiqué causalmente por qué Parquet y la validación vectorizada explican casi toda la ganancia de velocidad (`R^2 = 0.9981`), confirmando el óptimo dentro del intervalo de predicción al 95%. Finalmente, en análisis multivariado pude condensar 8 variables bioclimáticas en índices claros para un productor (`79.39%` de varianza en tres componentes) y demostrar con MANOVA (`Wilks = 0.0706` en municipios y `0.0991` en mercados) que los grupos difieren de manera simultánea sin caer en la inflación del `33.66%` de falsos positivos que producen 8 ANOVAs separados.

### Calidad en los Sistemas de Información

Al principio llevar registros individuales de tiempo y defectos en PSP parecía burocracia adicional, pero al llegar a E3 los datos hablaron por sí solos: la exactitud al estimar tiempos pasó de `73.15%` en E0 a `94.38%` global y el costo de arreglar errores bajó un tercio cuando empecé a revisar el diseño antes de correr pruebas. Evaluar el observatorio con ISO/IEC 25010 (`95.38/100`), ISO/IEC 25012 (`97.58/100`), MoProSoft y CMMI (Nivel 3 Definido) demostró que la calidad se prueba con números medidos en bitácoras, escaneos de secretos (`0` expuestos), cobertura de pruebas (`88.4%`) y cierre documentado de hallazgos (`5/5`). Esas evidencias objetivas permitieron acreditar los 6 criterios del Sello TDL.

## 5. Declaración final sobre el uso de IA generativa

Durante las cinco entregas utilicé el asistente **Antigravity (Google DeepMind / Gemini)** como apoyo de ingeniería de software y redacción técnica para estructurar los módulos de Python (`Pandera`, `GeoPandas`, `statsmodels`, `Altair` y `Streamlit`), generar el logotipo del observatorio (`tablero/assets/logo_citrodata.png`), automatizar pruebas en `pytest` y maquetar los reportes PDF en el molde oficial del TecNM. Ninguna cifra climática, precio mayorista, coordenada geográfica, estadística de ANOVA/MANOVA ni bitácora de disponibilidad provino de texto generado por IA: todos los datos se descargaron de fuentes abiertas verificables (`Open-Meteo`, `SNIIM` y `OpenStreetMap/INEGI`), y cada cálculo se ejecuta de forma determinista con semilla `23460323` en el repositorio público.
