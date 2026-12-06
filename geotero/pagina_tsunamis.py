
"""Página de GeoTero dedicada al monitoreo de tsunamis."""

import streamlit as st

from geotero.tsunamis import cargar_tsunamis
from geotero.resumen_tsunamis import (
    mostrar_indicadores_tsunamis,
    mostrar_evolucion_tsunamis
)
from geotero.mapas_tsunamis import mostrar_mapa_tsunamis
from geotero.estadisticas_tsunamis import (
    mostrar_distribucion_causas,
    mostrar_distribucion_alturas
)
from geotero.filtros_tsunamis import aplicar_filtros_tsunamis
from geotero.registros_tsunamis import mostrar_registros_tsunamis
from geotero.calidad_tsunamis import mostrar_calidad_tsunamis


def mostrar_seccion_tsunamis(
    seccion: str,
    dataframe
) -> None:
    """Muestra la sección seleccionada del módulo de tsunamis."""
    if seccion == "Resumen":
        st.header("Resumen de tsunamis")
        st.caption(
            "Panorama general del catálogo histórico de la NOAA."
        )
        mostrar_indicadores_tsunamis(dataframe)
        mostrar_evolucion_tsunamis(dataframe)

    elif seccion == "Mapa":
        st.header("Exploración geográfica")
        st.caption(
            "Distribución mundial de los eventos de tsunami registrados."
        )
        mostrar_mapa_tsunamis(dataframe)

    elif seccion == "Estadísticas":
        st.header("Análisis estadístico")
        st.caption(
            "Distribución de los eventos según sus causas "
            "y alturas máximas de ola."
        )
        mostrar_distribucion_causas(dataframe)
        mostrar_distribucion_alturas(dataframe)

    elif seccion == "Registros":
        st.header("Registro de tsunamis")
        st.caption(
            "Exploración de los eventos individuales del catálogo."
        )
        mostrar_registros_tsunamis(dataframe)

    elif seccion == "Calidad de datos":
        st.header("Calidad de datos")
        st.caption(
            "Controles de integridad y consistencia "
            "de los registros seleccionados."
        )
        mostrar_calidad_tsunamis(dataframe)


def mostrar_pagina_tsunamis() -> None:
    """Carga los datos y muestra la página de tsunamis."""
    st.title("🌊 Tsunamis")

    try:
        dataframe = cargar_tsunamis()
    except (FileNotFoundError, RuntimeError) as error:
        st.error(str(error))
        return

    dataframe_filtrado = aplicar_filtros_tsunamis(dataframe)

    seccion = st.radio(
        "Explorar tsunamis",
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

    mostrar_seccion_tsunamis(seccion, dataframe_filtrado)
