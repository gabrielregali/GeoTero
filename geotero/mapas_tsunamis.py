
"""Funciones para mostrar mapas de eventos de tsunamis."""

import pandas as pd
import plotly.express as px
import streamlit as st


# Traducción de los códigos de causas de NOAA.
CAUSAS_TSUNAMIS = {
    0: "Desconocida",
    1: "Terremoto",
    2: "Terremoto cuestionable",
    3: "Terremoto y deslizamiento",
    4: "Volcán y terremoto",
    5: "Volcán, terremoto y deslizamiento",
    6: "Volcán",
    7: "Volcán y deslizamiento",
    8: "Deslizamiento",
    9: "Meteorológica",
    10: "Explosión"
}


def mostrar_mapa_tsunamis(
    dataframe: pd.DataFrame
) -> None:
    """Muestra la distribución geográfica de los tsunamis."""

    if dataframe.empty:
        st.warning("No hay tsunamis para mostrar en el mapa.")
        return

    # Conservar eventos con coordenadas válidas.
    datos_mapa = dataframe[
        dataframe["latitude"].between(-90, 90)
        & dataframe["longitude"].between(-180, 180)
    ].copy()

    if datos_mapa.empty:
        st.warning(
            "No hay eventos con coordenadas válidas para mostrar."
        )
        return

    # Reemplazar los códigos de causa por sus nombres.
    datos_mapa["causa"] = datos_mapa["causeCode"].map(
        CAUSAS_TSUNAMIS
    )

    figura = px.scatter_geo(
        datos_mapa,
        lat="latitude",
        lon="longitude",
        color="causa",
        hover_name="locationName",
        hover_data={
            "country": True,
            "year": True,
            "maxWaterHeight": True,
            "eqMagnitude": True,
            "latitude": False,
            "longitude": False,
            "causeCode": False
        },
        projection="natural earth",
        labels={
            "causa": "Causa",
            "country": "País",
            "year": "Año",
            "maxWaterHeight": "Altura máxima (m)",
            "eqMagnitude": "Magnitud sísmica"
        }
    )

    figura.update_layout(
        height=650,
        margin=dict(l=0, r=0, t=30, b=0),
        legend_title_text="Causa del tsunami"
    )

    st.plotly_chart(
        figura,
        use_container_width=True
    )

    st.caption(
        "Cada punto representa un evento de tsunami. "
        "Los colores identifican la causa informada por NOAA. "
        "Se muestran únicamente los eventos con coordenadas válidas."
    )
