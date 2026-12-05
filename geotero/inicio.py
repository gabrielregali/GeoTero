
"""Página de inicio de GeoTero."""

from pathlib import Path

import streamlit as st

from geotero.navegacion import (
    pagina_terremotos,
    pagina_volcanes,
    pagina_tsunamis,
    pagina_integracion
)


RUTA_TERO = (
    Path(__file__).resolve().parent.parent
    / "assets"
    / "tero_geotero.png"
)


def mostrar_inicio() -> None:
    """Muestra la presentación general de GeoTero."""

    columna1, columna2 = st.columns([1, 5])

    with columna1:
        st.image(RUTA_TERO, width=130)

    with columna2:
        st.title("GeoTero")
        st.subheader("Siempre alerta. Siempre observando.")

    st.write(
        "GeoTero permite explorar y analizar información "
        "histórica sobre fenómenos naturales de todo el mundo."
    )

    st.divider()

    st.subheader("Fenómenos naturales")

    columna1, columna2, columna3 = st.columns(3)

    with columna1:
        with st.container(border=True):
            st.subheader("Terremotos")
            st.page_link(
                pagina_terremotos,
                label="Explorar módulo",
                use_container_width=True
            )
            st.write(
                "Exploración de eventos sísmicos registrados "
                "por el Servicio Geológico de Estados Unidos (USGS)."
            )

    with columna2:
        with st.container(border=True):
            st.subheader("Volcanes")
            st.page_link(
                pagina_volcanes,
                label="Explorar módulo",
                use_container_width=True
            )
            st.write(
                "Exploración de erupciones volcánicas registradas "
                "por el Smithsonian Global Volcanism Program."
            )

    with columna3:
        with st.container(border=True):
            st.subheader("Tsunamis")
            st.page_link(
                pagina_tsunamis,
                label="Explorar módulo",
                use_container_width=True
            )
            st.write(
                "Exploración de eventos históricos de tsunamis "
                "registrados por la Administración Nacional "
                "Oceánica y Atmosférica de Estados Unidos (NOAA)."
            )

    st.divider()

    st.subheader("Integración de fenómenos")

    with st.container(border=True):
        st.subheader("Terremotos y tsunamis")
        st.page_link(
            pagina_integracion,
            label="Explorar integración",
            use_container_width=True
        )
        st.write(
            "Análisis de correspondencias entre terremotos "
            "registrados por USGS y tsunamis registrados por NOAA, "
            "mediante criterios temporales y geográficos."
        )
