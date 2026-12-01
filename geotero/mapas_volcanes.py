
"""Funciones para mostrar mapas de erupciones volcánicas."""

import pandas as pd
import plotly.express as px
import streamlit as st


def mostrar_mapa_erupciones(
    dataframe: pd.DataFrame
) -> None:
    """Muestra los volcanes y la cantidad de erupciones registradas."""

    if dataframe.empty:
        st.warning("No hay erupciones para mostrar en el mapa.")
        return

    # Agrupar las erupciones por volcán.
    datos_mapa = (
        dataframe.groupby(
            ["volcano_id", "volcano_name"],
            as_index=False
        )
        .agg(
            cantidad_erupciones=("eruption_id", "count"),
            vei_maximo=("vei", "max"),
            primer_anio=("start_year", "min"),
            ultimo_anio=("start_year", "max"),
            latitude=("latitude", "first"),
            longitude=("longitude", "first")
        )
    )

    # Conservar solamente los volcanes con coordenadas.
    datos_mapa = datos_mapa.dropna(
        subset=["latitude", "longitude"]
    )

    if datos_mapa.empty:
        st.warning("No hay volcanes con coordenadas disponibles.")
        return

    figura = px.scatter_geo(
        datos_mapa,
        lat="latitude",
        lon="longitude",
        size="cantidad_erupciones",
        color="cantidad_erupciones",
        hover_name="volcano_name",
        hover_data={
            "cantidad_erupciones": True,
            "vei_maximo": True,
            "primer_anio": True,
            "ultimo_anio": True,
            "latitude": False,
            "longitude": False,
            "volcano_id": False
        },
        size_max=30,
        projection="natural earth",
        color_continuous_scale="YlOrRd",
        labels={
            "cantidad_erupciones": "Erupciones registradas",
            "vei_maximo": "VEI máximo",
            "primer_anio": "Primer año registrado",
            "ultimo_anio": "Último año registrado"
        }
    )

    figura.update_layout(
        height=650,
        margin=dict(l=0, r=0, t=30, b=0),
        coloraxis_colorbar_title="Erupciones"
    )

    st.plotly_chart(
        figura,
        use_container_width=True
    )

    st.caption(
        "Cada punto representa un volcán. "
        "El tamaño y el color indican la cantidad de erupciones "
        "registradas dentro de los filtros seleccionados. "
        "Las coordenadas corresponden a la ubicación del volcán "
        "informada por el Smithsonian."
    )

