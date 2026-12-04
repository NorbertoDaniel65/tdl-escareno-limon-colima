# Reporte de inteligencia citrícola para el cliente (2 páginas)
## CITRO-DATA LAB COLIMA: cuándo cortar, dónde vender y cómo anticipar el estrés climático en 2026

Dirigido a: Empacadoras, asociaciones de productores y comercializadoras de limón mexicano #5 en Tecomán, Armería, Manzanillo y Colima.  
Elaborado por: Norberto Daniel Escareño Montaño (`23460323`, TecNM Campus Colima)  
Fecha de corte: 3 de diciembre de 2026 | Certificación: Sello TDL (`6/6` criterios cumplidos)

## Resumen para tomar decisiones hoy

En Colima muchas ventas de limón en báscula se cierran con referencias informales del comprador. Este reporte resume tres hallazgos comprobados sobre 60 meses de clima real (Open-Meteo / Copernicus), 60 meses de precios mayoristas oficiales (SNIIM) y 1,074 puntos de infraestructura agrologística verificada en mapa (OpenStreetMap e INEGI). Cada cifra conserva su margen de incertidumbre para planear cortes, riegos y envíos sin promesas irreales.

## Hallazgo 1: Calendario de precios 2026 y ventana de mayor rentabilidad

El modelo estacional `SARIMA(1,1,0)(1,1,0)_12` se eligió entre cuatro modelos competidores porque logró el menor error en los 12 meses reales de prueba de 2025: un error porcentual medio de `3.04%` (`$0.89 MXN/kg` de diferencia promedio) y residuos aleatorios verificados (`Ljung-Box p = 0.777`).

* Ventana de precios altos (enero a abril de 2026): la menor oferta invernal empuja el precio frecuente en origen Colima hacia un pico proyectado de `$43.05 MXN/kg` en marzo de 2026 (rango probable al 95% de confianza: `$36.74` a `$50.44 MXN/kg`). En estos cuatro meses el precio esperado se mantiene por encima de `$33 MXN/kg`.
* Temporada baja y cosecha pico (junio a octubre de 2026): las lluvias de verano aumentan el volumen disponible y llevan el precio a un mínimo esperado de `$18.97 MXN/kg` en agosto de 2026 (intervalo al 95%: `$14.87` a `$24.21 MXN/kg`).
* Incertidumbre honesta: el intervalo al 95% se ensancha conforme avanza el año porque no es posible predecir huracanes ni bloqueos carreteros con 10 meses de anticipación. Por eso el pronóstico debe revisarse cada mes conforme entran los datos reales del SNIIM.

Acción recomendada: programar riegos de auxilio y nutrición foliar desde noviembre y diciembre para asegurar fruta de calibre #4 y #5 en febrero y marzo. Durante julio y agosto, evitar ventas urgentes en báscula local sin piso acordado y desviar fruta de segunda a la industria de aceite esencial en Tecomán.

## Hallazgo 2: Dónde conviene enviar y ventajas logísticas reales en Colima

La unión espacial con `GeoPandas` validó `1,074` nodos reales dentro de Colima (`874` huertas citrícolas, `169` empaques o bodegas, `18` mercados de abasto y `13` comercios frutícolas) y separó en cuarentena `90` puntos fuera de los límites estatales. Al mismo tiempo, el contraste estadístico `MANOVA` sobre los cuatro mercados mayoristas nacionales (`Colima`, `Guadalajara`, `CDMX` y `Monterrey`, `Wilks = 0.0991`, `p < 1e-105`) comprobó que las plazas tienen estructuras de precio, volatilidad y volumen claramente distintas.

* Corredor Tecomán y Armería: concentra el `77%` de la producción estatal (`55%` Tecomán y `22%` Armería). Tecomán queda a `54.1 km` del Puerto de Manzanillo y a `39.7 km` de la salida hacia Guadalajara por la Autopista 54D; Armería está a solo `31.5 km` del puerto.
* Diferencial frente a plazas destino: históricamente Guadalajara paga alrededor de `+$5` a `+$6 MXN/kg` sobre origen Colima, mientras CDMX y Monterrey amplían ese margen a `+$9` y `+$12 MXN/kg` en meses de escasez, lo que cubre con holgura el flete y la merma en embarques consolidados de 20 toneladas.

Acción recomendada: antes de cerrar precio en báscula local, revisar el diferencial neto en el tablero. Cuando el margen en Guadalajara o Monterrey supere el flete más `3%` de merma, consolidar viaje directo entre dos o tres productores medianos puede rescatar entre `$60,000` y `$120,000 MXN` por camión.

## Hallazgo 3: Cuatro microclimas distintos y alerta temprana de escasez

El análisis multivariado de 8 variables climáticas (`PCA` + `MANOVA` sobre 240 meses municipales, `Wilks = 0.0706`, `p < 1e-114`) demostró que los cuatro municipios citrícolas no comparten el mismo comportamiento climático, por lo que una sola recomendación estatal resulta imprecisa.

* Tres indicadores sencillos sintetizan el `79.39%` del clima estatal: `PC1` (Estrés termo-evaporativo y calor extremo, `36.08%`), `PC2` (Humedad pluvial de verano, `29.75%`) y `PC3` (Viento costero del Pacífico, `13.56%`).
* Perfiles por zona: Colima capital registra el mayor calor diurno y días de estrés arriba de `35 °C` (`PC1 = +0.990`), mientras Manzanillo y Tecomán tienen moderación nocturna y mayor influencia de brisa costera (`PC3 = +0.422` y `+0.513`). Cuando una zona combina alto calor seco (`+PC1`) con baja lluvia (`-PC2`), el árbol tira flor y la caída en oferta se refleja en el precio mayorista de 1 a 3 meses después (correlación cruzada significativa al 95%).

Acción recomendada: vigilar el tablero de `Mapa PCA` entre febrero y mayo. Si Tecomán o Armería entran al cuadrante de calor seco crítico, adelantar cobertura de riego y reservar fruta de primera para la subida de precio esperada en las siguientes 6 a 8 semanas.

## Por qué puede confiar en estas cifras (Sello TDL 6/6)

El observatorio opera automáticamente desde el 9 de noviembre de 2026 (`567.88` horas continuas y `100.0%` de disponibilidad en los últimos 14 días). Toda la información pasa por tres puertas automáticas de calidad que enviaron `101` registros defectuosos o fuera de estado a cuarentena sin borrarlos en silencio. Cada dato de la Capa Oro tiene `100%` de trazabilidad criptográfica (`SHA-256`), cero datos personales y `35` pruebas automáticas verificadas en GitHub.
