
"""Funciones para el análisis estadístico de terremotos."""

import streamlit as st
import plotly.express as px
import pandas as pd


def mostrar_estadisticas(dataframe: pd.DataFrame) -> None:
    """Muestra estadísticas descriptivas y distribuciones de terremotos."""

    if dataframe.empty:
        st.warning("No hay terremotos que coincidan con los filtros.")
        return

    st.subheader("Magnitudes")

    # Estadísticas de magnitud.
    magnitud_promedio = dataframe["magnitud"].mean()
    magnitud_mediana = dataframe["magnitud"].median()
    magnitud_desviacion = dataframe["magnitud"].std()
    magnitud_minima = dataframe["magnitud"].min()
    magnitud_maxima = dataframe["magnitud"].max()

    cantidad_mayor_6 = (dataframe["magnitud"] >= 6).sum()
    cantidad_mayor_7 = (dataframe["magnitud"] >= 7).sum()
    cantidad_mayor_8 = (dataframe["magnitud"] >= 8).sum()

    columna1, columna2, columna3 = st.columns(3)

    columna1.metric("Promedio", f"{magnitud_promedio:.2f}")
    columna2.metric("Mediana", f"{magnitud_mediana:.2f}")
    columna3.metric("Desviación estándar", f"{magnitud_desviacion:.2f}")

    columna1, columna2, columna3 = st.columns(3)

    columna1.metric("Magnitud mínima", f"{magnitud_minima:.1f}")
    columna2.metric("Magnitud máxima", f"{magnitud_maxima:.1f}")
    columna3.metric("Cantidad de eventos", f"{len(dataframe):,}")

    columna1, columna2, columna3 = st.columns(3)

    columna1.metric("Magnitud ≥ 6", f"{cantidad_mayor_6:,}")
    columna2.metric("Magnitud ≥ 7", f"{cantidad_mayor_7:,}")
    columna3.metric("Magnitud ≥ 8", f"{cantidad_mayor_8:,}")

    # Distribución de magnitudes.
    figura_magnitudes = px.histogram(
        dataframe,
        x="magnitud",
        nbins=30,
        title="Distribución de magnitudes",
        labels={"magnitud": "Magnitud", "count": "Cantidad de terremotos"}
    )

    st.plotly_chart(figura_magnitudes, use_container_width=True)

    st.divider()

    st.subheader("Profundidades")

    # Se excluyen los registros sin profundidad informada.
    datos_profundidad = dataframe.dropna(subset=["profundidad_km"])
    profundidades = datos_profundidad["profundidad_km"]

    if profundidades.empty:
        st.info("No hay datos de profundidad disponibles.")
        return

    profundidad_promedio = profundidades.mean()
    profundidad_mediana = profundidades.median()
    profundidad_maxima = profundidades.max()
    profundidad_faltante = dataframe["profundidad_km"].isna().sum()

    columna1, columna2, columna3, columna4 = st.columns(4)

    columna1.metric(
        "Promedio (km)",
        f"{profundidad_promedio:.1f}"
    )

    columna2.metric(
        "Mediana (km)",
        f"{profundidad_mediana:.1f}"
    )

    columna3.metric(
        "Máxima (km)",
        f"{profundidad_maxima:.1f}"
    )

    columna4.metric(
        "Sin profundidad",
        f"{profundidad_faltante:,}"
    )

    # Distribución de profundidades.
    figura_profundidades = px.histogram(
        datos_profundidad,
        x="profundidad_km",
        nbins=40,
        title="Distribución de profundidades",
        labels={
            "profundidad_km": "Profundidad (km)",
            "count": "Cantidad de terremotos"
        }
    )

    st.plotly_chart(figura_profundidades, use_container_width=True)
