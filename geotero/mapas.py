
"""Funciones para la visualización geográfica de terremotos."""

import pandas as pd
import plotly.express as px
import streamlit as st


def mostrar_mapa_terremotos(dataframe: pd.DataFrame) -> None:
    """Muestra un mapa mundial con epicentros opcionales."""

    st.subheader("Distribución mundial de terremotos")

    mostrar_epicentros = st.toggle(
        "Mostrar epicentros",
        value=False
    )

    if not mostrar_epicentros:

        # Mostrar solamente el mapa base.
        figura = px.scatter_map(
            lat=[],
            lon=[],
            zoom=1,
            center={
                "lat": 0,
                "lon": 0
            },
            map_style="open-street-map"
        )

        figura.update_layout(
            height=600,
            margin={
                "l": 0,
                "r": 0,
                "t": 0,
                "b": 0
            }
        )

        st.plotly_chart(
            figura,
            use_container_width=True
        )

        return

    # Preparar los eventos con información geográfica válida.
    datos_mapa = dataframe.dropna(
        subset=[
            "latitud",
            "longitud",
            "profundidad_km",
            "magnitud"
        ]
    ).copy()

    datos_mapa = datos_mapa[
        datos_mapa["latitud"].between(-90, 90)
        & datos_mapa["longitud"].between(-180, 180)
    ]

    if datos_mapa.empty:
        st.info(
            "No hay terremotos con datos geográficos "
            "válidos para mostrar."
        )
        return

    # Crear el mapa con los epicentros.
    figura = px.scatter_map(
        datos_mapa,
        lat="latitud",
        lon="longitud",
        color="profundidad_km",
        size="magnitud",
        hover_name="ubicacion",
        hover_data={
            "id": True,
            "fecha_hora": True,
            "magnitud": ":.1f",
            "profundidad_km": ":.1f",
            "latitud": ":.3f",
            "longitud": ":.3f"
        },
        color_continuous_scale="Viridis",
        size_max=14,
        opacity=0.7,
        zoom=1,
        center={
            "lat": 0,
            "lon": 0
        },
        map_style="open-street-map",
        labels={
            "profundidad_km": "Profundidad (km)",
            "magnitud": "Magnitud",
            "fecha_hora": "Fecha y hora",
            "latitud": "Latitud",
            "longitud": "Longitud"
        }
    )

    figura.update_layout(
        height=600,
        margin={
            "l": 0,
            "r": 0,
            "t": 0,
            "b": 0
        }
    )

    st.plotly_chart(
        figura,
        use_container_width=True
    )

    st.caption(
        f"Se representan {len(datos_mapa):,} terremotos "
        "con coordenadas y profundidad válidas."
    )
