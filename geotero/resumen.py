
"""Funciones para mostrar el resumen general de terremotos."""

import pandas as pd
import streamlit as st


def mostrar_indicadores(dataframe: pd.DataFrame) -> None:
    """Muestra los principales indicadores de los terremotos filtrados."""
    if dataframe.empty:
        st.warning("No hay terremotos que coincidan con los filtros.")
        return

    cantidad = len(dataframe)
    magnitud_maxima = dataframe["magnitud"].max()
    magnitud_promedio = dataframe["magnitud"].mean()
    profundidad_promedio = dataframe["profundidad_km"].mean()

    columna1, columna2, columna3, columna4 = st.columns(4)

    columna1.metric(
        "Terremotos",
        f"{cantidad:,}"
    )

    columna2.metric(
        "Magnitud máxima",
        f"{magnitud_maxima:.1f}"
    )

    columna3.metric(
        "Magnitud promedio",
        f"{magnitud_promedio:.2f}"
    )

    columna4.metric(
        "Profundidad promedio (km)",
        f"{profundidad_promedio:.1f}"
    )


def mostrar_evolucion_anual(dataframe: pd.DataFrame) -> None:
    """Muestra la evolución histórica anual o por década."""
    if dataframe.empty:
        st.info(
            "No hay datos disponibles para mostrar la evolución histórica."
        )
        return

    st.subheader("Evolución histórica")

    vista = st.radio(
        "Agrupar por:",
        options=["Por año", "Por década"],
        horizontal=True
    )

    if vista == "Por año":
        agrupacion = dataframe.groupby("anio").size()
        columna_x = "anio"
        etiqueta_x = "Año"

    else:
        dataframe = dataframe.copy()
        dataframe["decada"] = (dataframe["anio"] // 10) * 10

        agrupacion = dataframe.groupby("decada").size()
        columna_x = "decada"
        etiqueta_x = "Década"

    datos_grafico = agrupacion.reset_index(name="cantidad")

    st.bar_chart(
        datos_grafico,
        x=columna_x,
        y="cantidad",
        x_label=etiqueta_x,
        y_label="Cantidad de terremotos"
    )
