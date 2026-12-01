
"""Elementos visuales generales de la aplicación GeoTero."""

import streamlit as st


def mostrar_encabezado() -> None:
    """Muestra la cabecera principal de GeoTero."""

    with st.container(border=True):

        st.title("🌎 GeoTero")

        st.subheader(
            "El mundo está en movimiento. "
            "Nosotros lo observamos."
        )

        st.caption(
            "MONITOREO · ANÁLISIS · FENÓMENOS NATURALES"
        )
