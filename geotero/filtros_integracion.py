
"""Funciones para filtrar los datos de integración."""

import pandas as pd
import streamlit as st


def aplicar_filtros_integracion(
    dataframe: pd.DataFrame
) -> pd.DataFrame:
    """Permite filtrar las relaciones entre terremotos y tsunamis."""

    st.sidebar.header("Filtros")

    if dataframe.empty:
        st.sidebar.info("No hay relaciones disponibles para filtrar.")
        return dataframe.copy()

    # Selección del período histórico.
    anio_minimo = int(dataframe["tsunami_anio"].min())
    anio_maximo = int(dataframe["tsunami_anio"].max())

    rango_anios = st.sidebar.slider(
        "Período histórico",
        min_value=anio_minimo,
        max_value=anio_maximo,
        value=(anio_minimo, anio_maximo)
    )

    # Selección del rango de magnitud.
    magnitud_minima = float(dataframe["magnitud_usgs"].min())
    magnitud_maxima = float(dataframe["magnitud_usgs"].max())

    rango_magnitud = st.sidebar.slider(
        "Magnitud del terremoto (USGS)",
        min_value=magnitud_minima,
        max_value=magnitud_maxima,
        value=(magnitud_minima, magnitud_maxima),
        step=0.1
    )

    # Selección de la distancia máxima.
    distancia_maxima = st.sidebar.slider(
        "Distancia máxima entre eventos (km)",
        min_value=0.0,
        max_value=100.0,
        value=100.0,
        step=1.0
    )

    # Selección del tipo de correspondencia.
    tipo_correspondencia = st.sidebar.selectbox(
        "Tipo de correspondencia",
        options=[
            "Todas",
            "Candidato único",
            "Candidatos múltiples"
        ]
    )

    # Selección del país.
    paises = sorted(
        dataframe["tsunami_pais"].dropna().unique().tolist()
    )

    pais_seleccionado = st.sidebar.selectbox(
        "País del tsunami",
        options=["Todos"] + paises
    )

    # Preparar las condiciones de filtrado.
    filtro_anio = dataframe["tsunami_anio"].between(
        rango_anios[0],
        rango_anios[1]
    )

    filtro_magnitud = dataframe["magnitud_usgs"].between(
        rango_magnitud[0],
        rango_magnitud[1]
    )

    filtro_distancia = (
        dataframe["distancia_km"] <= distancia_maxima
    )

    if tipo_correspondencia == "Candidato único":
        filtro_correspondencia = (
            dataframe["cantidad_candidatos"] == 1
        )

    elif tipo_correspondencia == "Candidatos múltiples":
        filtro_correspondencia = (
            dataframe["cantidad_candidatos"] > 1
        )

    else:
        filtro_correspondencia = pd.Series(
            True,
            index=dataframe.index
        )

    if pais_seleccionado != "Todos":
        filtro_pais = (
            dataframe["tsunami_pais"] == pais_seleccionado
        )
    else:
        filtro_pais = pd.Series(
            True,
            index=dataframe.index
        )

    # Aplicar todos los filtros.
    dataframe_filtrado = dataframe[
        filtro_anio
        & filtro_magnitud
        & filtro_distancia
        & filtro_correspondencia
        & filtro_pais
    ].copy()

    st.sidebar.divider()

    st.sidebar.metric(
        "Relaciones seleccionadas",
        f"{len(dataframe_filtrado):,}"
    )

    return dataframe_filtrado
