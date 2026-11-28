
"""Funciones para filtrar los datos de terremotos."""

import pandas as pd
import streamlit as st


def aplicar_filtros(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Permite seleccionar período, magnitud y profundidad."""

    st.sidebar.header("Filtros")

    anio_minimo = int(dataframe["anio"].min())
    anio_maximo = int(dataframe["anio"].max())

    rango_anios = st.sidebar.slider(
        "Período histórico",
        min_value=anio_minimo,
        max_value=anio_maximo,
        value=(anio_minimo, anio_maximo)
    )

    magnitud_minima = st.sidebar.slider(
        "Magnitud mínima",
        min_value=5.0,
        max_value=9.5,
        value=5.0,
        step=0.1
    )

    categorias_profundidad = [
        "Superficial",
        "Intermedio",
        "Profundo",
        "Sin dato de profundidad"
    ]

    profundidades_seleccionadas = st.sidebar.pills(
        "Profundidad",
        options=categorias_profundidad,
        selection_mode="multi",
        default=categorias_profundidad
    )

    # Clasificar los terremotos según su profundidad.
    condiciones_profundidad = {
        "Superficial": (
            (dataframe["profundidad_km"] >= 0)
            & (dataframe["profundidad_km"] <= 70)
        ),
        "Intermedio": (
            (dataframe["profundidad_km"] > 70)
            & (dataframe["profundidad_km"] <= 300)
        ),
        "Profundo": dataframe["profundidad_km"] > 300,
        "Sin dato de profundidad": (
            dataframe["profundidad_km"].isna()
            | (dataframe["profundidad_km"] < 0)
        )
    }

    # Combinar las categorías seleccionadas.
    filtro_profundidad = pd.Series(
        False,
        index=dataframe.index
    )

    for categoria in profundidades_seleccionadas:
        filtro_profundidad = (
            filtro_profundidad
            | condiciones_profundidad[categoria]
        )

    # Aplicar todos los filtros.
    dataframe_filtrado = dataframe[
        (dataframe["anio"] >= rango_anios[0])
        & (dataframe["anio"] <= rango_anios[1])
        & (dataframe["magnitud"] >= magnitud_minima)
        & filtro_profundidad
    ]

    st.sidebar.divider()

    st.sidebar.metric(
        "Terremotos seleccionados",
        f"{len(dataframe_filtrado):,}"
    )

    return dataframe_filtrado
