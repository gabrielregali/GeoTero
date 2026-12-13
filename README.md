# GeoTero

**Siempre alerta. Siempre observando.**

GeoTero es una aplicación desarrollada en Python que permite consultar, visualizar y analizar información histórica sobre fenómenos naturales a escala global.

Integra fuentes de datos científicos oficiales para explorar terremotos, erupciones volcánicas y tsunamis, identificar patrones y analizar relaciones entre distintos fenómenos.

## Aplicación

La aplicación permite explorar los datos mediante mapas interactivos, indicadores, estadísticas, filtros y registros detallados.

![Pantalla de inicio de GeoTero](docs/capturas/inicio.png)

**Acceder a la aplicación:** [GeoTero – Streamlit](https://geotero.streamlit.app/)

## Funcionalidades

### Terremotos

Utiliza información del **United States Geological Survey (USGS)** para explorar eventos sísmicos registrados a escala mundial.

- Visualización geográfica de terremotos.
- Consulta de registros y características de los eventos.
- Filtros por período, magnitud, profundidad y ubicación.
- Análisis estadístico y evolución temporal.
- Evaluación de la calidad de los datos.

![Mapa de terremotos](docs/capturas/mapa_terremotos.png)

![Estadísticas de terremotos](docs/capturas/estadisticas_terremotos.png)

![Registros de terremotos](docs/capturas/registro_terremotos.png)

![Calidad de datos de terremotos](docs/capturas/calidad_terremotos.png)

### Volcanes

Utiliza información del **Smithsonian Global Volcanism Program** para explorar erupciones volcánicas registradas desde 1950.

- Distribución geográfica de los volcanes.
- Consulta de erupciones y características de los eventos.
- Filtros por período, ubicación y otros atributos disponibles.
- Análisis estadístico de la actividad volcánica.
- Evaluación de la calidad de los datos.

![Mapa de volcanes](docs/capturas/mapa_volcanes.png)

### Tsunamis

Utiliza información de la base histórica **NOAA Historical Tsunami Database (HazEL)** para explorar eventos de tsunami registrados desde 1950.

- Visualización geográfica de los eventos.
- Consulta de registros y características de los tsunamis.
- Filtros y análisis estadístico.
- Exploración de variables relacionadas con las causas, la altura del agua y los efectos registrados.
- Evaluación de la calidad de los datos.

Para los análisis que requieren una selección de eventos con mayor respaldo documental, se utilizan los códigos de validez 3 y 4 de NOAA.

![Mapa de tsunamis](docs/capturas/mapa_tsunamis.png)

![Calidad de datos de tsunamis](docs/capturas/calidad_tsunamis.png)

### Integración de terremotos y tsunamis

Este módulo relaciona información de dos fuentes independientes: los registros de terremotos del USGS y las referencias sísmicas incluidas en el catálogo de tsunamis de NOAA.

El objetivo es identificar correspondencias entre eventos y construir un conjunto de datos integrado que permita explorar ambas fuentes en conjunto.

Para establecer las correspondencias se aplican los siguientes criterios:

- **Diferencia temporal:** hasta una hora entre los registros.
- **Distancia geográfica:** hasta 100 km entre las ubicaciones de referencia NOAA y USGS.
- **Diferencia de magnitud:** hasta una unidad.
- **Desempate:** cuando existen varios candidatos, se prioriza la menor diferencia temporal y, en segundo lugar, la menor distancia.

El catálogo obtenido contiene **740 correspondencias**: 662 identificadas con un único candidato y 78 con múltiples candidatos.

El módulo permite consultar los resultados mediante cinco secciones:

- Resumen de las relaciones identificadas.
- Mapa geográfico de los eventos relacionados.
- Estadísticas y análisis de las correspondencias.
- Registros detallados.
- Evaluación de la calidad de la integración.

![Evolución de la integración](docs/capturas/evolucion_integracion.png)

![Mapa de integración](docs/capturas/mapa_integracion.png)

## Generación del catálogo de integración

El catálogo de relaciones entre terremotos y tsunamis se genera mediante un script auxiliar ubicado en `scripts/`.

Desde la carpeta principal del proyecto y con el entorno virtual activado, ejecutar:

```powershell
python -m scripts.comparar_terremotos
```

El proceso consulta y compara las referencias disponibles, aplica los criterios de correspondencia y genera el archivo:

`data/processed/relaciones_terremotos_tsunamis.csv`

La aplicación utiliza este catálogo procesado para mostrar los resultados del módulo de integración.

## Estructura del proyecto

```text
GeoTero/
├── app.py
├── geotero/
│   ├── Módulos principales de cada fenómeno natural
│   ├── Módulo de integración de terremotos y tsunamis
│   ├── Componentes de visualización, navegación y presentación
│   ├── Funcionalidades de filtrado, estadísticas y registros
│   └── Análisis y controles de calidad de datos
├── scripts/
│   └── Herramientas auxiliares para descarga,
│       actualización, comparación y verificación de datos
├── tests/
│   └── Pruebas automatizadas de los módulos principales
├── data/
│   ├── raw/
│   └── processed/
├── assets/
├── docs/
│   └── capturas/
├── .streamlit/
├── requirements.txt
└── README.md
```

### Organización del proyecto

- **`app.py`:** punto de entrada de la aplicación Streamlit.
- **`geotero/`:** contiene la lógica de la aplicación, organizada en módulos para el análisis de los fenómenos, la integración de datos y los componentes de presentación.
- **`scripts/`:** reúne herramientas auxiliares para obtener, actualizar, comparar y verificar los datos.
- **`tests/`:** contiene las pruebas automatizadas.
- **`data/`:** almacena los datos originales y los conjuntos procesados utilizados por la aplicación.
- **`assets/`:** contiene los recursos gráficos.
- **`docs/`:** reúne las capturas de pantalla y documentación visual del proyecto.
- **`.streamlit/`:** contiene la configuración visual de la aplicación.

## Tecnologías utilizadas

- **Python 3.14.2:** lenguaje de programación utilizado para desarrollar la aplicación.
- **Streamlit 1.67.0:** construcción de la interfaz web interactiva.
- **Pandas 3.1.1:** carga, manipulación, filtrado y análisis de datos.
- **Plotly 7.2.0:** generación de gráficos y visualizaciones interactivas.
- **Requests 2.34.2:** comunicación con servicios y fuentes de datos mediante solicitudes HTTP.
- **Unittest:** desarrollo y ejecución de pruebas automatizadas.
- **Git y GitHub:** control de versiones y almacenamiento del código fuente.

Las dependencias del proyecto se encuentran declaradas en `requirements.txt`.

## Fuentes de datos

GeoTero utiliza información proveniente de las siguientes fuentes científicas:
- **USGS – United States Geological Survey:** catálogo de terremotos.
  https://earthquake.usgs.gov/
- **Smithsonian Global Volcanism Program:** información histórica sobre volcanes y erupciones.
  https://volcano.si.edu/
- **NOAA – National Oceanic and Atmospheric Administration:** base histórica de tsunamis.
  https://www.ngdc.noaa.gov/hazel/

## Alcance y limitaciones

GeoTero es una herramienta de consulta y análisis de información histórica. No constituye un sistema de predicción de fenómenos naturales ni emite alertas en tiempo real.

Es importante considerar las siguientes limitaciones:

- Los catálogos utilizados pueden contener registros incompletos, valores faltantes o diferencias en sus criterios de recopilación.
- Los mapas representan únicamente los registros que cuentan con coordenadas geográficas válidas.
- Para determinados análisis de tsunamis se seleccionan los eventos con códigos de validez NOAA 3 y 4.
- Las correspondencias identificadas entre terremotos y tsunamis representan relaciones construidas a partir de criterios temporales, geográficos y de magnitud. No demuestran por sí mismas una relación causal.
- La distancia utilizada en la integración se calcula entre las ubicaciones de referencia de los registros NOAA y USGS. No representa necesariamente la distancia entre el epicentro real y el punto de generación del tsunami.
- Las coordenadas de los registros de tsunamis no representan necesariamente el punto exacto de generación del fenómeno ni los límites de una zona inundada.
- Los círculos y elementos gráficos utilizados en los mapas son recursos de visualización y no representan áreas de impacto, propagación o inundación.
- Los casos con múltiples candidatos requieren considerar las limitaciones de los criterios de correspondencia utilizados.
- Los filtros aplicados durante la exploración no modifican los archivos originales.

Los resultados deben interpretarse teniendo en cuenta el origen, la cobertura y las características de cada fuente de información.

## Instalación y ejecución

### Requisitos previos

- Python 3.14.2.
- Git (opcional, para clonar el repositorio).

### 1. Clonar el repositorio

```powershell
git clone https://github.com/gabrielregali/GeoTero.git
```

Ingresar a la carpeta del proyecto:

```powershell
cd GeoTero
```

### 2. Crear un entorno virtual

```powershell
python -m venv .venv
```

### 3. Activar el entorno virtual

En Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias

```powershell
pip install -r requirements.txt
```

### 5. Ejecutar la aplicación

```powershell
streamlit run app.py
```

Streamlit iniciará la aplicación y permitirá acceder a ella desde el navegador.

## Pruebas automatizadas

El proyecto incorpora pruebas desarrolladas con el módulo `unittest` de Python.

Se encuentran organizadas en la carpeta `tests/` y contemplan los principales módulos de la aplicación:

- Calidad de datos.
- Integración de terremotos y tsunamis.
- Terremotos.
- Tsunamis.
- Volcanes.

Para ejecutar todas las pruebas desde la carpeta principal del proyecto:

```powershell
python -m unittest discover -s tests -v
```

En la última ejecución de verificación se obtuvieron **58 pruebas aprobadas**.

## Estilo y documentación del código

Durante el desarrollo se realizaron controles de estilo y documentación para favorecer la legibilidad y el mantenimiento del código.

Se utilizaron las siguientes herramientas:

- **pycodestyle:** verificación de convenciones de estilo PEP 8.
- **pydocstyle:** revisión de docstrings según las convenciones PEP 257.

## Estado del proyecto

GeoTero integra cuatro módulos de consulta y análisis de fenómenos naturales, incorpora herramientas de procesamiento de datos, visualizaciones interactivas y pruebas automatizadas.

El proyecto se desarrolló como trabajo académico y representa una aplicación práctica de programación modular, manipulación de datos, visualización y análisis de información proveniente de fuentes científicas.

---

## Contexto académico

Proyecto académico desarrollado para la asignatura **Programación 1** de la **Tecnicatura Superior en Ciencia de Datos e Inteligencia Artificial del ISTEA**.
