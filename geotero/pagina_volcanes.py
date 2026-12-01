
"""
Página de GeoTero dedicada al monitoreo de erupciones volcánicas.
"""

import streamlit as st

from geotero.volcanes import cargar_volcanes
from geotero.resumen_volcanes import (
    mostrar_indicadores_volcanes,
    mostrar_evolucion_volcanes
)
from geotero.mapas_volcanes import mostrar_mapa_erupciones
from geotero.estadisticas_volcanes import (
    mostrar_distribucion_vei,
    mostrar_volcanes_mas_activos
)
from geotero.filtros_volcanes import aplicar_filtros_volcanes
from geotero.registros_volcanes import mostrar_registros_volcanes
from geotero.calidad_volcanes import mostrar_calidad_volcanes


def mostrar_seccion_volcanes(
    seccion: str,
    dataframe
) -> None:
    """Muestra la sección volcánica seleccionada."""

    if seccion == "Resumen":
        st.header("Resumen de erupciones volcánicas")
        st.caption(
            "Panorama general del catálogo histórico del "
            "Smithsonian Global Volcanism Program."
        )
        mostrar_indicadores_volcanes(dataframe)
        mostrar_evolucion_volcanes(dataframe)

    elif seccion == "Mapa":
        st.header("Exploración geográfica")
        st.caption(
            "Distribución mundial de los volcanes y sus "
            "erupciones registradas."
        )
        mostrar_mapa_erupciones(dataframe)

    elif seccion == "Estadísticas":
        st.header("Análisis estadístico")
        st.caption(
            "Distribución del índice de explosividad volcánica "
            "y actividad de los volcanes."
        )
        mostrar_distribucion_vei(dataframe)
        mostrar_volcanes_mas_activos(dataframe)

    elif seccion == "Registros":
        st.header("Registro de erupciones volcánicas")
        st.caption(
            "Exploración de los eventos individuales del catálogo."
        )
        mostrar_registros_volcanes(dataframe)

    elif seccion == "Calidad de datos":
        st.header("Calidad de datos")
        st.caption(
            "Controles de integridad y consistencia "
            "de los registros seleccionados."
        )
        mostrar_calidad_volcanes(dataframe)


def mostrar_pagina_volcanes() -> None:
    """Muestra la página completa de erupciones volcánicas."""

    st.title("🌋 Erupciones volcánicas")

    try:
        dataframe = cargar_volcanes()
    except (FileNotFoundError, RuntimeError) as error:
        st.error(str(error))
        return

    dataframe_filtrado = aplicar_filtros_volcanes(dataframe)

    seccion = st.radio(
        "Explorar fenómenos volcánicos",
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

    mostrar_seccion_volcanes(seccion, dataframe_filtrado)

