# GeoTero

**Siempre alerta. Siempre observando.**

GeoTero es una aplicación desarrollada en Python que permite consultar, visualizar y analizar información histórica sobre fenómenos naturales a escala global.

Integra fuentes de datos científicas oficiales para explorar terremotos, erupciones volcánicas y tsunamis, identificar patrones y analizar relaciones entre distintos fenómenos mediante herramientas geográficas, estadísticas e históricas.

## Aplicación

GeoTero reúne cuatro módulos de exploración:

- Terremotos.
- Erupciones volcánicas.
- Tsunamis.
- Integración de terremotos y tsunamis.

**Aplicación web:** [GeoTero en Streamlit Cloud](https://geotero.streamlit.app/)

### Inicio

![Página de inicio de GeoTero](docs/capturas/inicio.png)

## Funcionalidades

### Terremotos

- Consulta del catálogo sísmico del Servicio Geológico de Estados Unidos (USGS).
- Catálogo histórico desde 1950, con magnitudes iguales o superiores a 5.
- Visualización geográfica de epicentros mediante mapas interactivos.
- Filtros por período, magnitud y profundidad.
- Estadísticas y gráficos históricos.
- Exploración y descarga de registros individuales.
- Análisis de calidad de los datos.

![Mapa de terremotos](docs/capturas/mapa_terremotos.png)

![Estadísticas de terremotos](docs/capturas/estadisticas_terremotos.png)

![Registros de terremotos](docs/capturas/registro_terremotos.png)

![Calidad de datos de terremotos](docs/capturas/calidad_terremotos.png)

### Erupciones volcánicas

- Consulta del catálogo histórico del Smithsonian Global Volcanism Program.
- Exploración de erupciones volcánicas registradas desde 1950.
- Visualización geográfica de volcanes y su actividad eruptiva.
- Filtros por período, índice de explosividad volcánica (VEI) y volcán.
- Estadísticas sobre explosividad y actividad volcánica.
- Exploración y descarga de registros individuales.
- Análisis de calidad de los datos.

![Mapa de volcanes](docs/capturas/mapa_volcanes.png)

### Tsunamis

- Consulta del catálogo histórico de tsunamis de la Administración Nacional Oceánica y Atmosférica de Estados Unidos (NOAA).
- Registros históricos desde 1950.
- Selección de eventos según los códigos de validez 3 y 4 de NOAA.
- Visualización geográfica de los eventos y sus causas.
- Filtros por período, país, causa y altura máxima de ola.
- Estadísticas sobre causas y distribución de alturas.
- Exploración y descarga de registros individuales.
- Análisis de calidad de los datos.

![Mapa de tsunamis](docs/capturas/mapa_tsunamis.png)

![Calidad de datos de tsunamis](docs/capturas/calidad_tsunamis.png)

### Integración de terremotos y tsunamis

Este módulo permite explorar correspondencias entre eventos del catálogo de tsunamis de NOAA y terremotos registrados por USGS.

La integración utiliza las referencias de terremotos informadas por NOAA y busca correspondencias en el catálogo sísmico de USGS.

Para identificar candidatos se consideran simultáneamente los siguientes criterios:

- Diferencia temporal de hasta una hora.
- Distancia de hasta 100 km entre las ubicaciones de referencia NOAA y USGS.
- Diferencia de magnitud de hasta un punto.

Cuando existen varios candidatos posibles, se selecciona el que presenta la menor diferencia temporal y, como segundo criterio, la menor distancia geográfica.

El catálogo integrado contiene 740 correspondencias identificadas. De ellas, 662 tienen un único candidato y 78 presentan candidatos múltiples que requieren revisión.

El módulo incluye cinco secciones:

- **Resumen:** indicadores generales y evolución histórica de las relaciones.
- **Mapa:** visualización geográfica de los terremotos y tsunamis relacionados.
- **Estadísticas:** distribución de magnitudes, distancias y cantidad de candidatos.
- **Registros:** exploración y descarga de las correspondencias individuales.
- **Calidad de datos:** controles de integridad, consistencia y detección de casos que requieren revisión.

![Evolución histórica de las relaciones entre terremotos y tsunamis](docs/capturas/evolucion_integracion.png)

![Mapa de relaciones entre terremotos y tsunamis](docs/capturas/mapa_integracion.png)

### Generación del catálogo de integración

El archivo `comparar_terremotos.py` permite reproducir el proceso de identificación de correspondencias entre terremotos y tsunamis.

Para ejecutarlo se necesitan los históricos consolidados de terremotos de USGS y tsunamis de NOAA. El proceso consulta además el catálogo de terremotos de NOAA y genera el archivo `data/processed/relaciones_terremotos_tsunamis.csv`, utilizado por el módulo de integración.

Ejecutar desde la carpeta principal del proyecto:

```bash
python comparar_terremotos.py
```

El proceso requiere conexión a Internet para consultar los datos de NOAA.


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
- En el módulo de tsunamis se seleccionan los eventos con códigos de validez NOAA 3 y 4. Los registros restantes no forman parte del conjunto filtrado utilizado para su exploración.
- En la integración, las correspondencias se establecen mediante criterios temporales y geográficos. Estas coincidencias no demuestran por sí solas una relación causal.
- La distancia utilizada para identificar candidatos corresponde a la separación entre las ubicaciones de referencia NOAA y USGS. No representa la distancia entre los puntos del mapa de tsunami y terremoto.
- Las coordenadas de los tsunamis informadas por NOAA no necesariamente representan el punto de generación ni la zona de inundación.
- Los círculos del mapa de integración son elementos visuales que contienen ambas ubicaciones con un margen adicional. No representan áreas de impacto ni de propagación.
- Los candidatos múltiples indican que más de un terremoto USGS cumple los criterios de búsqueda y requieren revisión.
- Los filtros permiten explorar los registros disponibles, pero no modifican los datos originales.

## Instalación y ejecución

### Requisitos

- Python 3.
- Git.

### Clonar el repositorio

```bash
git clone https://github.com/gabrielregali/GeoTero.git
cd GeoTero
```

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

GeoTero incorpora pruebas automatizadas desarrolladas con el módulo `unittest` de Python.

Para ejecutar la suite completa:

```bash
python -m unittest discover -s tests -v
```

La suite incluye 58 pruebas que verifican el funcionamiento de los distintos componentes y los controles de calidad de los datos y las relaciones integradas.

## Estado del proyecto

GeoTero integra cuatro módulos de exploración y análisis de fenómenos naturales: terremotos, erupciones volcánicas, tsunamis e integración de terremotos y tsunamis.

El proyecto combina procesamiento de datos, visualizaciones interactivas, análisis estadístico y controles de calidad, utilizando catálogos científicos oficiales.

---

Proyecto académico desarrollado para la asignatura Programación 1 de la Tecnicatura Superior en Ciencia de Datos e Inteligencia Artificial del ISTEA.