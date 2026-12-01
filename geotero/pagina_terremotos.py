
"""
Página de GeoTero dedicada al monitoreo de terremotos.
"""

from pathlib import Path

import pandas as pd
import streamlit as st

from geotero.estadisticas import mostrar_estadisticas
from geotero.filtros import aplicar_filtros
from geotero.mapas import mostrar_mapa_terremotos
from geotero.registros import mostrar_tabla
from geotero.calidad import mostrar_calidad
from geotero.resumen import (
    mostrar_indicadores,
    mostrar_evolucion_anual
)


RUTA_DATOS = (
    Path(__file__).parent.parent
    / "data"
    / "processed"
    / "terremotos_completo.csv"
)


@st.cache_data
def cargar_terremotos() -> pd.DataFrame:
    """Carga la base histórica consolidada de terremotos."""

    dataframe = pd.read_csv(RUTA_DATOS)

    dataframe["fecha_hora"] = pd.to_datetime(
        dataframe["fecha_hora"],
        utc=True
    )

    return dataframe


def mostrar_seccion(
    seccion: str,
    dataframe: pd.DataFrame
) -> None:
    """Muestra la sección seleccionada por el usuario."""

    if seccion == "Resumen":
        st.header("Resumen de terremotos")
        st.caption(
            "Panorama general del catálogo histórico del USGS."
        )
        mostrar_indicadores(dataframe)
        mostrar_evolucion_anual(dataframe)

    elif seccion == "Mapa":
        st.header("Exploración geográfica")
        st.caption(
            "Distribución mundial de los terremotos registrados."
        )
        mostrar_mapa_terremotos(dataframe)

    elif seccion == "Estadísticas":
        st.header("Análisis estadístico")
        st.caption(
            "Análisis descriptivo y distribución de los "
            "terremotos seleccionados."
        )
        mostrar_estadisticas(dataframe)

    elif seccion == "Registros":
        st.header("Registro de terremotos")
        st.caption(
            "Exploración de los eventos individuales del catálogo."
        )
        mostrar_tabla(dataframe)

    elif seccion == "Calidad de datos":
        st.header("Calidad de datos")
        st.caption(
            "Controles de integridad y consistencia "
            "de los registros seleccionados."
        )
        mostrar_calidad(dataframe)


def mostrar_pagina_terremotos() -> None:
    """Muestra la página completa de terremotos."""

    st.title("🌍 Terremotos")

    if not RUTA_DATOS.exists():
        st.error(
            "No se encontró la base histórica de terremotos."
        )
        return

    dataframe = cargar_terremotos()

    dataframe_filtrado = aplicar_filtros(dataframe)

    seccion = st.radio(
        "Explorar terremotos",
        [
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

    mostrar_seccion(seccion, dataframe_filtrado)
