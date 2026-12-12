# proyecto-supermercado-powerbi-python
Dashboard interactivo de análisis comercial y logístico para supermercados desarrollado con Python (generación de datos) y Power BI (modelado estrella y DAX)
# 📊 Dashboard Comercial y Logístico (Python + Power BI)

Proyecto end-to-end de Business Intelligence que abarca desde la generación sintética de datos transaccionales en **Python** hasta el modelado dimensional y visualización interactiva en **Power BI**.

![Vista previa del Dashboard](dashboard.png)

## 🎯 Objetivo del Proyecto
Brindar una herramienta interactiva para la toma de decisiones comerciales y operativas de una cadena de supermercados, permitiendo responder preguntas clave como:
* ¿Cuál es la evolución mensual de la facturación y dónde se producen los picos de demanda?
* ¿Qué categorías de productos lideran los ingresos?
* ¿Qué relación existe entre el costo de flete cobrado y el volumen real de unidades entregadas por cada transportista?

## 🗂️ Arquitectura y Modelado de Datos
1. **Generación de Datos (`generar_datos_supermercado.py`):** Script en Python para simular registros realistas de ventas en góndola, catálogo de productos y despachos logísticos.
2. **Esquema Estrella en Power BI:** Modelo relacional limpio con relaciones activas de uno a varios (`1:*`) y filtro cruzado único:
   * **Tablas de Hechos:** `ventas_pos_gondola` y `logistica_despachos`.
   * **Tablas de Dimensiones:** `maestro_productos` y `Calendario` (con ordenamiento cronológico mediante `Mes Num`).

## 🧮 Medidas DAX Principales
Para calcular los ingresos combinando información entre distintas tablas del modelo se utilizó iteración contextual:
```dax
Facturación Total = 
SUMX(
    ventas_pos_gondola, 
    ventas_pos_gondola[unidades_vendidas] * RELATED(maestro_productos[precio_venta])
)
```

## 💡 Principales Insights
* **Estacionalidad:** Octubre concentra el mayor pico de facturación del trimestre analizado, superando los $1.070M.
* **Mix de Categorías:** *Deco para el hogar*, *Jardín* y *Electro Hogar* representan el motor principal de ingresos.
* **Eficiencia Logística:** *LogiExpress* lidera tanto el volumen de unidades entregadas como el costo total de flete, mientras que *FrioSur Logística* presenta la menor relación de entregas frente al costo cobrado.

## 🛠️ Herramientas Utilizadas
* **Python** (Generación y estructuración de datasets)
* **Power BI Desktop** (Modelado estrella, DAX, Visualización e Interactividad)
