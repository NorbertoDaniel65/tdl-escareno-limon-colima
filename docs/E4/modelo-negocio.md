# Modelo de negocio y sostenibilidad: CITRO-DATA LAB COLIMA

Autor: Norberto Daniel Escareño Montaño (`23460323`)  
Fecha: 3 de diciembre de 2026  
Referencia: Entrega E4 (Proyecto Integrador Trusted Data Lab)

## 1. Problema económico y propuesta de valor

En la entrevista de campo de 22 minutos realizada en el corredor Tecomán y Colima al inicio del proyecto, el productor confirmó que las ventas semanales en báscula suelen cerrarse sin consultar datos oficiales actualizados del SNIIM ni medir el estrés climático de la huerta. En un embarque estándar de 20 toneladas de limón mexicano con semilla #5, una diferencia de 3 a 6 pesos por kilogramo equivale a entre `$60,000` y `$120,000 MXN` por camión.

CITRO-DATA LAB COLIMA convierte datos abiertos dispersos (clima diario de Copernicus/Open-Meteo, cotizaciones oficiales de SNIIM e infraestructura de OpenStreetMap e INEGI) en un tablero web y reportes semanales auditados bajo ISO/IEC 25012 y el Sello TDL. Un encargado de empaque puede revisar en menos de tres minutos el precio pronosticado para las siguientes semanas, el margen libre de flete entre Colima, Guadalajara, CDMX y Monterrey, y la alerta de estrés termo-evaporativo por municipio.

## 2. Segmentos de clientes: quién paga y por qué

| Segmento de cliente | Dolor actual | Qué obtiene del observatorio | Disposición de pago estimada |
| :--- | :--- | :--- | :--- |
| Empacadoras y comercializadoras de Tecomán y Armería (objetivo primario) | Negocian a ciegas contra intermediarios locales y pierden margen al elegir plaza destino. | Semáforo mensual `SARIMA` (`MAPE 3.04%`), margen neto contra GDL/CDMX/MTY y alertas climáticas anticipadas. | `$2,500 MXN/mes` por empacadora (se paga solo mejorando `$0.13 MXN/kg` en un solo camión de 20 ton). |
| Asociaciones de productores y consejos citrícolas (COEPLIM, cooperativas) | Necesitan respaldo técnico para defender precios de piso y gestionar apoyos de riego en estiaje. | Tablero público comunitario patrocinado, reporte mensual en PDF y mapa geoespacial de zonas críticas. | `$8,000` a `$15,000 MXN/mes` por convenio institucional semestral o anual. |
| Compradores mayoristas, agroindustrias de aceite esencial y plataformas agrotech | Requieren series históricas limpias sin dedicar ingenieros a mantener scrapers diarios. | Acceso directo a la Capa Oro en Apache Parquet (`CC BY 4.0` o licencia comercial extendida) y API de consulta. | `$6,500 MXN/mes` en esquema Datos como Servicio (DaaS). |

## 3. Estructura de precios (modelo híbrido freemium + B2B)

El modelo adopta una capa abierta de impacto regional combinada con dos planes comerciales de suscripción:

1. Plan Comunitario Productor (`$0 MXN/mes`): acceso libre al tablero público web con el semáforo de precios 2026, el mapa geoespacial de Colima y el dataset histórico bajo licencia `CC BY 4.0`. Sirve como canal de adquisición y confianza con el sector local.
2. Plan Empacadora Pro (`$2,500 MXN/mes` o `$25,000 MXN/año`): incluye reporte ejecutivo semanal en PDF enviado cada lunes por correo o WhatsApp, simulador de margen libre de flete y merma hacia Guadalajara, CDMX y Monterrey, y alertas tempranas cuando el índice `PC1` supera el umbral de sequía en Tecomán o Armería.
3. Plan Comercializadora / Datos como Servicio (`$6,500 MXN/mes`): acceso automatizado por API/Parquet al corte diario certificado con `100%` de linaje `SHA-256`, soporte de integración a ERP y consultoría trimestral de calidad de datos ISO/IEC 25012.

## 4. Estructura de costos de operación real

### Escenario A: Operación actual (MVP en producción, 0 a 10 clientes piloto)

El observatorio opera hoy con costo de infraestructura de `$0 USD/mes` aprovechando herramientas abiertas y capas gratuitas estables:

| Rubro operativo | Herramienta actual | Costo mensual real |
| :--- | :--- | :---: |
| Captura de clima y precios | Open-Meteo API (4 req/día, `<0.04%` cuota) + SNIIM portal público + OSM | `$0 MXN` |
| Orquestación diaria y CI/CD | GitHub Actions (`captura-bronce.yml` y `ci-calidad.yml`, ~45 min/mes) | `$0 MXN` |
| Almacenamiento por capas | Repositorio Git + Apache Parquet ZSTD (`< 5 MB` totales) | `$0 MXN` |
| Publicación del tablero | Streamlit Community Cloud | `$0 MXN` |
| Costo total infraestructura MVP | Operación verificada durante 567.88 horas continuas | `$0 MXN/mes` |

### Escenario B: Operación comercial escalada (10 a 50 empacadoras pagadoras)

Para ofrecer acuerdos de nivel de servicio (SLA) comerciales, dominio propio, envíos automatizados de reportes y servidor dedicado sin hibernación:

| Rubro operativo escalado | Servicio estimado | Costo mensual (MXN) |
| :--- | :--- | :---: |
| Servidor web y API (VPS / Cloud Run 2 vCPU, 2 GB RAM) | Hosting dedicado sin suspensión para tablero y API Parquet | `$750 MXN` |
| Dominio `.mx` + correo transaccional y notificaciones | Dominio `citrodatalab.mx` + servicio SMTP / WhatsApp Business API | `$550 MXN` |
| Respaldos cifrados y monitoreo de observabilidad | Almacenamiento de objetos S3/GCS + alertas de frescura 24/7 | `$350 MXN` |
| Imprevistos y certificados | Reserva técnica mensual | `$200 MXN` |
| Costo fijo mensual escalado | Infraestructura lista para producción comercial | `$1,850 MXN/mes` |

## 5. Punto de equilibrio, retorno para el cliente y proyección del primer año

* Punto de equilibrio operativo: con un solo cliente del Plan Empacadora Pro (`$2,500 MXN/mes`), la plataforma cubre el `100%` de los costos fijos del escenario escalado (`$1,850 MXN/mes`) y genera utilidad operativa desde el primer suscriptor.
* Retorno de inversión (ROI) para el cliente: si una empacadora de Tecomán utiliza el observatorio para mejorar apenas `$3.00 MXN/kg` en un solo camión de 20 toneladas al mes (`$60,000 MXN` adicionales), obtiene un retorno de `24x` sobre su suscripción mensual de `$2,500 MXN`.
* Escenario conservador a 12 meses (en el corredor citrícola de Colima operan más de 80 empacadoras y comercializadoras registradas en Tecomán, Armería y Manzanillo): captar 8 clientes del Plan Empacadora Pro (`$20,000 MXN/mes`) y 2 clientes del Plan DaaS (`$13,000 MXN/mes`) produce ingresos mensuales de `$33,000 MXN` (`$396,000 MXN/año`) con un margen bruto de infraestructura superior al `94%`, dejando presupuesto suficiente para soporte técnico y expansión hacia limón persa en Veracruz y Michoacán.
