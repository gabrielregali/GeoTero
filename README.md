# GeoTero

**Siempre alerta. Siempre observando.**

GeoTero es una aplicación desarrollada en Python que permite consultar, visualizar y analizar información histórica sobre fenómenos naturales a escala global.

El proyecto integra fuentes de datos científicas oficiales para explorar terremotos, erupciones volcánicas y tsunamis, identificar patrones y facilitar la interpretación de información geográfica e histórica.

## Objetivo

Desarrollar una herramienta interactiva que reúna información de distintas fuentes científicas en una única aplicación, permitiendo explorar fenómenos naturales desde una perspectiva geográfica, estadística e histórica.

## Funcionalidades

### Terremotos

- Consulta de información sísmica del Servicio Geológico de Estados Unidos (USGS).
- Catálogo histórico de terremotos de magnitud igual o superior a 5, desde 1950.
- Visualización geográfica de epicentros mediante mapas interactivos.
- Filtros por período, magnitud y profundidad.
- Estadísticas y gráficos históricos.
- Exploración y descarga de registros individuales.
- Análisis de calidad de los datos.

### Erupciones volcánicas

- Consulta del catálogo histórico del Smithsonian Global Volcanism Program.
- Exploración de erupciones volcánicas registradas desde 1950.
- Visualización geográfica de volcanes y su actividad eruptiva.
- Filtros por período, índice de explosividad volcánica (VEI) y volcán.
- Estadísticas sobre explosividad y actividad volcánica.
- Exploración y descarga de registros individuales.
- Análisis de calidad de los datos.

### Tsunamis

- Consulta del catálogo histórico de tsunamis de la Administración Nacional Oceánica y Atmosférica de Estados Unidos (NOAA).
- Registros históricos desde 1950.
- Selección de eventos según los códigos de validez 3 y 4 de NOAA.
- Visualización geográfica de los eventos y sus causas.
- Filtros por período, país, causa y altura máxima de ola.
- Estadísticas sobre causas y distribución de alturas.
- Exploración y descarga de registros individuales.
- Análisis de calidad de los datos.

## Tecnologías utilizadas

- **Python:** lenguaje de programación.
- **Streamlit:** desarrollo de la interfaz web interactiva.
- **Pandas:** procesamiento y análisis de datos.
- **Plotly:** visualizaciones, gráficos y mapas interactivos.
- **Requests:** consultas a servicios web y APIs.
- **Unittest:** pruebas automatizadas.

## Fuentes de datos

GeoTero utiliza las siguientes fuentes científicas oficiales:

- [USGS - Earthquake Hazards Program](https://earthquake.usgs.gov/)
- [USGS - Earthquake Catalog API](https://earthquake.usgs.gov/fdsnws/event/1/)
- [Smithsonian - Global Volcanism Program](https://volcano.si.edu/)
- [NOAA - Historical Tsunami Database (HazEL)](https://www.ngdc.noaa.gov/hazel/hazard-service/api/v1/tsunamis/events)

## Alcance y limitaciones

- GeoTero trabaja con catálogos históricos de fenómenos naturales. No realiza predicciones ni emite alertas en tiempo real.
- La disponibilidad y precisión de la información dependen de los registros publicados por cada organismo científico.
- Los catálogos pueden contener datos incompletos, especialmente en eventos históricos.
- Los mapas representan únicamente los registros que cuentan con coordenadas geográficas válidas.
- En el módulo de tsunamis se seleccionan los eventos con códigos de validez NOAA 3 y 4. Los registros restantes no forman parte del conjunto utilizado para el análisis.
- Los filtros permiten explorar los registros disponibles, pero no modifican los datos originales de las fuentes.

## Instalación y ejecución

### Requisitos

- Python 3.
- Git.

### Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
cd GeoTero
```

Reemplazar `URL_DEL_REPOSITORIO` por la dirección del repositorio de GitHub.

### Crear un entorno virtual

```bash
python -m venv .venv
```

### Activar el entorno virtual

En Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Instalar las dependencias

```bash
pip install -r requirements.txt
```

### Ejecutar la aplicación

```bash
streamlit run app.py
```

La aplicación se abrirá en el navegador.

## Pruebas

GeoTero incorpora pruebas automatizadas mediante el módulo `unittest` de Python.

Para ejecutarlas:

```bash
python -m unittest discover -s tests -v
```

Las pruebas verifican el procesamiento, las validaciones y el manejo de archivos de datos.

## Estado del proyecto

GeoTero integra actualmente tres módulos de exploración: terremotos, erupciones volcánicas y tsunamis.

El proyecto se encuentra en desarrollo. Una posible evolución contempla incorporar herramientas para analizar relaciones entre distintos fenómenos naturales, aprovechando los identificadores y referencias disponibles en las fuentes de datos.

## Autoría

Proyecto académico desarrollado para la asignatura Programación 1 de la Tecnicatura Superior en Ciencia de Datos e Inteligencia Artificial del ISTEA.