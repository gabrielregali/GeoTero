# GeoTero

**El mundo está en movimiento. Nosotros lo observamos.**

GeoTero es una aplicación desarrollada en Python que permite consultar, visualizar y analizar información sobre fenómenos naturales a escala global.

El proyecto utiliza fuentes de datos científicas oficiales para explorar eventos, identificar patrones y facilitar la interpretación de información geográfica e histórica.

## Objetivo

Desarrollar una herramienta de consulta y análisis de fenómenos naturales que reúna información de distintas fuentes en una única aplicación interactiva.

## Funcionalidades

### Terremotos

- Consulta de información sísmica del Servicio Geológico de Estados Unidos (USGS).
- Base histórica de terremotos de magnitud igual o superior a 5, desde 1950.
- Visualización geográfica de epicentros mediante mapas interactivos.
- Filtros por período, magnitud y profundidad.
- Estadísticas y gráficos históricos.
- Consulta de registros individuales.
- Análisis de calidad de los datos.

## Tecnologías utilizadas

- **Python:** lenguaje de programación.
- **Streamlit:** desarrollo de la interfaz web interactiva.
- **Pandas:** procesamiento y análisis de datos.
- **Plotly:** visualizaciones y mapas interactivos.
- **Requests:** consultas a servicios web y APIs.

## Fuentes de datos

- [USGS - Earthquake Hazards Program](https://earthquake.usgs.gov/)
- [USGS - Earthquake Catalog API](https://earthquake.usgs.gov/fdsnws/event/1/)

## Instalación y ejecución

### Requisitos

- Python 3.14 o compatible.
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

GeoTero se encuentra en desarrollo. La primera etapa está dedicada al módulo de terremotos. Se prevé incorporar información sobre erupciones volcánicas, tsunamis y relaciones entre fenómenos naturales.

## Autoría

Proyecto académico desarrollado para la asignatura Programación 1 de la Tecnicatura Superior en Ciencia de Datos e Inteligencia Artificial del ISTEA.