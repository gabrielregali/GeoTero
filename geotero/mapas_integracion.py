
"""Funciones para mostrar el mapa de relaciones entre terremotos y tsunamis."""

import math

import pandas as pd
import plotly.graph_objects as go
import streamlit as st


COLORES_INTENSIDAD = [
    "rgba(244, 166, 166, 0.35)",
    "rgba(235, 130, 137, 0.35)",
    "rgba(220, 100, 111, 0.35)",
    "rgba(205, 75, 91, 0.35)",
    "rgba(190, 55, 76, 0.35)",
    "rgba(170, 35, 62, 0.35)",
    "rgba(150, 20, 50, 0.35)",
    "rgba(125, 5, 38, 0.35)",
    "rgba(109, 0, 26, 0.35)"
]

COLORES_BORDE = [
    "#E58A91",
    "#D96C78",
    "#CC5362",
    "#BC3D50",
    "#AA2C43",
    "#981D37",
    "#85112E",
    "#760526",
    "#6D001A"
]


def calcular_punto_medio(
    latitud_1: float,
    longitud_1: float,
    latitud_2: float,
    longitud_2: float
) -> tuple:
    """Calcula el punto medio geográfico entre dos coordenadas."""

    latitud_1 = math.radians(latitud_1)
    longitud_1 = math.radians(longitud_1)
    latitud_2 = math.radians(latitud_2)
    longitud_2 = math.radians(longitud_2)

    x = (
        math.cos(latitud_1) * math.cos(longitud_1)
        + math.cos(latitud_2) * math.cos(longitud_2)
    )

    y = (
        math.cos(latitud_1) * math.sin(longitud_1)
        + math.cos(latitud_2) * math.sin(longitud_2)
    )

    z = math.sin(latitud_1) + math.sin(latitud_2)

    longitud_media = math.atan2(y, x)
    hipotenusa = math.sqrt(x ** 2 + y ** 2)
    latitud_media = math.atan2(z, hipotenusa)

    return (
        math.degrees(latitud_media),
        math.degrees(longitud_media)
    )

def calcular_distancia_geografica(
    latitud_1: float,
    longitud_1: float,
    latitud_2: float,
    longitud_2: float
) -> float:
    """Calcula la distancia entre dos coordenadas geográficas en km."""

    radio_tierra = 6371.0

    latitud_1 = math.radians(latitud_1)
    latitud_2 = math.radians(latitud_2)

    diferencia_latitud = latitud_2 - latitud_1
    diferencia_longitud = math.radians(
        longitud_2 - longitud_1
    )

    a = (
        math.sin(diferencia_latitud / 2) ** 2
        + math.cos(latitud_1)
        * math.cos(latitud_2)
        * math.sin(diferencia_longitud / 2) ** 2
    )

    distancia_angular = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    return radio_tierra * distancia_angular


def calcular_circulo_geografico(
    latitud_centro: float,
    longitud_centro: float,
    radio_km: float,
    cantidad_puntos: int = 48
) -> tuple:
    """Genera las coordenadas de un círculo geográfico."""

    radio_tierra = 6371.0
    distancia_angular = radio_km / radio_tierra

    latitud_centro = math.radians(latitud_centro)
    longitud_centro = math.radians(longitud_centro)

    longitudes = []
    latitudes = []

    for numero in range(cantidad_puntos + 1):

        angulo = (
            2 * math.pi * numero / cantidad_puntos
        )

        latitud = math.asin(
            math.sin(latitud_centro)
            * math.cos(distancia_angular)
            + math.cos(latitud_centro)
            * math.sin(distancia_angular)
            * math.cos(angulo)
        )

        longitud = longitud_centro + math.atan2(
            math.sin(angulo)
            * math.sin(distancia_angular)
            * math.cos(latitud_centro),
            math.cos(distancia_angular)
            - math.sin(latitud_centro) * math.sin(latitud)
        )

        latitudes.append(math.degrees(latitud))
        longitudes.append(
            (math.degrees(longitud) + 180) % 360 - 180
        )

    return longitudes, latitudes


def mostrar_mapa_integracion(
    dataframe: pd.DataFrame
) -> None:
    """Muestra terremotos USGS y tsunamis NOAA relacionados."""

    if dataframe.empty:
        st.warning("No hay relaciones para mostrar en el mapa.")
        return

    # Seleccionar tsunamis de validez probable o confirmada.
    # Excluir eventos lacustres, fluviales e interiores identificados.
    ids_excluidos = [
        3073,
        3571,
        3572,
        3573,
        3574,
        3586,
        5836
    ]

    datos_seleccionados = dataframe[
        dataframe["tsunami_validez"].isin([3, 4])
        & ~dataframe["tsunami_id"].isin(ids_excluidos)
    ].copy()

    columnas_coordenadas = [
        "terremoto_latitud",
        "terremoto_longitud",
        "tsunami_latitud",
        "tsunami_longitud"
    ]

    datos_mapa = datos_seleccionados.dropna(
        subset=columnas_coordenadas
    ).copy()

    for columna in columnas_coordenadas:
        datos_mapa[columna] = pd.to_numeric(
            datos_mapa[columna],
            errors="coerce"
        )

    datos_mapa = datos_mapa.dropna(
        subset=columnas_coordenadas
    )

    datos_mapa = datos_mapa[
        datos_mapa["terremoto_latitud"].between(-90, 90)
        & datos_mapa["terremoto_longitud"].between(-180, 180)
        & datos_mapa["tsunami_latitud"].between(-90, 90)
        & datos_mapa["tsunami_longitud"].between(-180, 180)
    ].copy()

    if datos_mapa.empty:
        st.warning(
            "No hay relaciones con coordenadas válidas para mostrar."
        )
        return

    figura = go.Figure()

    # Agrupar las relaciones según la magnitud del terremoto.
    limites_magnitud = [
        4.9, 5.5, 6.0, 6.5, 7.0,
        7.5, 8.0, 8.5, 9.0, 9.6
    ]

    datos_mapa["grupo_magnitud"] = pd.cut(
        datos_mapa["magnitud_usgs"],
        bins=limites_magnitud,
        labels=False
    )

    # Preparar las superficies geográficas.
    for grupo in range(len(COLORES_INTENSIDAD)):

        datos_grupo = datos_mapa[
            datos_mapa["grupo_magnitud"] == grupo
        ]

        if datos_grupo.empty:
            continue

        longitudes_circulos = []
        latitudes_circulos = []

        for _, registro in datos_grupo.iterrows():

            latitud_media, longitud_media = calcular_punto_medio(
                registro["terremoto_latitud"],
                registro["terremoto_longitud"],
                registro["tsunami_latitud"],
                registro["tsunami_longitud"]
            )

            distancia_puntos = calcular_distancia_geografica(
                registro["terremoto_latitud"],
                registro["terremoto_longitud"],
                registro["tsunami_latitud"],
                registro["tsunami_longitud"]
            )

            radio_km = (distancia_puntos / 2) + 10

            longitudes, latitudes = calcular_circulo_geografico(
                latitud_media,
                longitud_media,
                radio_km
            )

            longitudes_circulos.extend(longitudes + [None])
            latitudes_circulos.extend(latitudes + [None])

        figura.add_trace(
            go.Scattergeo(
                lon=longitudes_circulos,
                lat=latitudes_circulos,
                mode="lines",
                fill="toself",
                fillcolor=COLORES_INTENSIDAD[grupo],
                line={
                    "color": COLORES_BORDE[grupo],
                    "width": 1
                },
                name=f"Magnitud grupo {grupo + 1}",
                hoverinfo="skip",
                showlegend=False
            )
        )

    # Preparar las líneas de conexión.
    longitudes_lineas = []
    latitudes_lineas = []

    for _, registro in datos_mapa.iterrows():

        longitudes_lineas.extend([
            registro["terremoto_longitud"],
            registro["tsunami_longitud"],
            None
        ])

        latitudes_lineas.extend([
            registro["terremoto_latitud"],
            registro["tsunami_latitud"],
            None
        ])

    figura.add_trace(
        go.Scattergeo(
            lon=longitudes_lineas,
            lat=latitudes_lineas,
            mode="lines",
            name="Conexión entre eventos",
            line={
                "width": 3,
                "color": "rgba(109, 0, 26, 0.9)"
            },
            hoverinfo="skip"
        )
    )

    # Información emergente de los terremotos.
    datos_terremotos = datos_mapa[
        [
            "usgs_id",
            "anio",
            "magnitud_usgs",
            "terremoto_ubicacion",
            "terremoto_profundidad_km",
            "fecha_hora_usgs"
        ]
    ].values

    figura.add_trace(
        go.Scattergeo(
            lon=datos_mapa["terremoto_longitud"],
            lat=datos_mapa["terremoto_latitud"],
            mode="markers",
            name="Terremoto USGS",
            marker={
                "size": 18,
                "color": "#2563EB",
                "opacity": 1,
                "line": {
                    "color": "#FFFFFF",
                    "width": 2
                }
            },
            customdata=datos_terremotos,
            hovertemplate=(
                "<b>Terremoto USGS</b><br>"
                "ID: %{customdata[0]}<br>"
                "Año: %{customdata[1]}<br>"
                "Magnitud: %{customdata[2]:.1f}<br>"
                "Ubicación: %{customdata[3]}<br>"
                "Profundidad: %{customdata[4]} km<br>"
                "Fecha y hora: %{customdata[5]}"
                "<extra></extra>"
            )
        )
    )

    # Información emergente de los tsunamis.
    datos_tsunamis = datos_mapa[
        [
            "tsunami_id",
            "tsunami_anio",
            "tsunami_pais",
            "tsunami_ubicacion",
            "tsunami_altura_maxima",
            "distancia_km"
        ]
    ].values

    figura.add_trace(
        go.Scattergeo(
            lon=datos_mapa["tsunami_longitud"],
            lat=datos_mapa["tsunami_latitud"],
            mode="markers",
            name="Tsunami NOAA",
            marker={
                "size": 11,
                "color": "#E59A32",
                "opacity": 1,
                "line": {
                    "color": "#FFFFFF",
                    "width": 2
                }
            },
            customdata=datos_tsunamis,
            hovertemplate=(
                "<b>Tsunami NOAA</b><br>"
                "ID: %{customdata[0]}<br>"
                "Año: %{customdata[1]}<br>"
                "País: %{customdata[2]}<br>"
                "Ubicación: %{customdata[3]}<br>"
                "Altura máxima: %{customdata[4]} m<br>"
                "Distancia al terremoto: %{customdata[5]:.2f} km"
                "<extra></extra>"
            )
        )
    )

    # Escala de colores de magnitud.
    figura.add_trace(
        go.Scattergeo(
            lon=[None],
            lat=[None],
            mode="markers",
            showlegend=False,
            hoverinfo="skip",
            marker={
                "size": 0,
                "color": [5],
                "cmin": 5,
                "cmax": 9.5,
                "colorscale": [
                    [0, "#F4A6A6"],
                    [0.5, "#C43D50"],
                    [1, "#6D001A"]
                ],
                "showscale": True,
                "colorbar": {
                    "title": {
                        "text": "Magnitud USGS"
                    },
                    "thickness": 14
                }
            }
        )
    )


    figura.update_layout(
        height=700,
        margin={
            "l": 0,
            "r": 90,
            "t": 30,
            "b": 0
        },
        legend={
            "x": 0.01,
            "y": 0.99,
            "xanchor": "left",
            "yanchor": "top",
            "bgcolor": "rgba(255, 255, 255, 0.8)"
        },
        legend_title_text="Eventos y relaciones",
        geo={
            "projection": {
                "type": "natural earth"
            },
            "showland": True
        }
    )


    st.plotly_chart(
        figura,
        use_container_width=True
    )

    st.caption(
        "Los círculos contienen ambas ubicaciones y agregan un margen "
        "de 10 km. Su color representa la magnitud del terremoto USGS. "
        "Las líneas conectan los eventos asociados, pero no representan "
        "trayectorias de propagación. Las coordenadas de los tsunamis "
        "son las informadas por NOAA y no necesariamente indican el "
        "punto de generación o la zona de inundación. Las "
        "correspondencias con terremotos USGS se establecen mediante "
        "criterios temporales y geográficos, pero no demuestran "
        "por sí solas una relación causal."
    )
