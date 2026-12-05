
"""Página de GeoTero dedicada a la integración de terremotos y tsunamis."""

import streamlit as st
import pandas as pd

from geotero.integracion import cargar_integracion
from geotero.filtros_integracion import aplicar_filtros_integracion
from geotero.mapas_integracion import mostrar_mapa_integracion
from geotero.resumen_integracion import (
    mostrar_indicadores_integracion,
    mostrar_evolucion_integracion
)
from geotero.estadisticas_integracion import (
    mostrar_estadisticas_integracion
)
from geotero.registros_integracion import (
    mostrar_registros_integracion
)
from geotero.calidad_integracion import (
    mostrar_calidad_integracion
)

def mostrar_seccion_integracion(
    seccion: str,
    dataframe: pd.DataFrame
) -> None:
    """Muestra la sección seleccionada del módulo de integración."""

    if seccion == "Resumen":
        st.header("Resumen de relaciones")
        st.caption(
            "Panorama general de las correspondencias entre "
            "los catálogos NOAA y USGS."
        )
        mostrar_indicadores_integracion(dataframe)
        mostrar_evolucion_integracion(dataframe)

    elif seccion == "Mapa":
        st.header("Relaciones geográficas")
        st.caption(
            "Distribución geográfica de los terremotos y tsunamis "
            "relacionados mediante criterios temporales y geográficos."
        )
        mostrar_mapa_integracion(dataframe)

    elif seccion == "Estadísticas":
        st.header("Análisis estadístico")
        st.caption(
            "Distribución de magnitudes, distancias y candidatos "
            "en las correspondencias identificadas."
        )
        mostrar_estadisticas_integracion(dataframe)

    elif seccion == "Registros":
        st.header("Registro de relaciones")
        st.caption(
            "Exploración de las correspondencias individuales "
            "entre los catálogos NOAA y USGS."
        )
        mostrar_registros_integracion(dataframe)

    elif seccion == "Calidad de datos":
        st.header("Calidad de datos")
        st.caption(
            "Controles de integridad y consistencia de las "
            "correspondencias entre los catálogos NOAA y USGS."
        )
        mostrar_calidad_integracion(dataframe)


def mostrar_pagina_integracion() -> None:
    """Carga los datos y muestra la página de integración."""

    st.title("🌍 Integración de terremotos y tsunamis")

    try:
        dataframe = cargar_integracion()
    except (FileNotFoundError, RuntimeError) as error:
        st.error(str(error))
        return

    dataframe_filtrado = aplicar_filtros_integracion(dataframe)

    seccion = st.radio(
        "Explorar integración",
        options=[
            "Resumen",
            "Mapa",
            "Estadísticas",
            "Registros",
            "Calidad de datos"
        ],
        horizontal=True,
        label_visibility="collapsed"
    )

    st.divider()

    mostrar_seccion_integracion(seccion, dataframe_filtrado)
