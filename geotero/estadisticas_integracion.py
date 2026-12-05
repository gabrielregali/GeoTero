
"""Funciones para analizar estadísticamente la integración."""

import pandas as pd
import plotly.express as px
import streamlit as st


def mostrar_distribucion_magnitudes(
    dataframe: pd.DataFrame
) -> None:
    """Muestra estadísticas y distribución de magnitudes USGS."""

    datos_magnitudes = dataframe.dropna(
        subset=["magnitud_usgs"]
    )

    if datos_magnitudes.empty:
        st.info("No hay datos disponibles sobre magnitudes.")
        return

    st.subheader("Magnitudes de los terremotos")

    magnitud_promedio = datos_magnitudes["magnitud_usgs"].mean()
    magnitud_mediana = datos_magnitudes["magnitud_usgs"].median()
    magnitud_minima = datos_magnitudes["magnitud_usgs"].min()
    magnitud_maxima = datos_magnitudes["magnitud_usgs"].max()

    columna1, columna2, columna3, columna4 = st.columns(4)

    columna1.metric("Promedio", f"{magnitud_promedio:.2f}")
    columna2.metric("Mediana", f"{magnitud_mediana:.2f}")
    columna3.metric("Mínima", f"{magnitud_minima:.1f}")
    columna4.metric("Máxima", f"{magnitud_maxima:.1f}")

    figura = px.histogram(
        datos_magnitudes,
        x="magnitud_usgs",
        nbins=20,
        labels={
            "magnitud_usgs": "Magnitud USGS",
            "count": "Cantidad de relaciones"
        }
    )

    figura.update_layout(
        height=450,
        yaxis_title="Cantidad de relaciones"
    )

    st.plotly_chart(
        figura,
        use_container_width=True
    )


def mostrar_distribucion_distancias(
    dataframe: pd.DataFrame
) -> None:
    """Muestra la distribución de distancias entre NOAA y USGS."""

    datos_distancias = dataframe.dropna(
        subset=["distancia_km"]
    )

    if datos_distancias.empty:
        st.info("No hay datos disponibles sobre distancias.")
        return

    st.subheader("Distancias entre referencias NOAA y USGS")

    figura = px.histogram(
        datos_distancias,
        x="distancia_km",
        nbins=20,
        labels={
            "distancia_km": "Distancia (km)",
            "count": "Cantidad de relaciones"
        }
    )

    figura.update_layout(
        height=450,
        yaxis_title="Cantidad de relaciones"
    )

    st.plotly_chart(
        figura,
        use_container_width=True
    )

    st.caption(
        "La distancia representa la separación entre las ubicaciones "
        "de referencia de NOAA y USGS utilizadas para establecer "
        "las correspondencias. No representa la distancia entre "
        "el tsunami y el terremoto en el mapa."
    )


def mostrar_cantidad_candidatos(
    dataframe: pd.DataFrame
) -> None:
    """Muestra la cantidad de candidatos USGS por relación."""

    datos_candidatos = dataframe.dropna(
        subset=["cantidad_candidatos"]
    )

    if datos_candidatos.empty:
        st.info("No hay datos disponibles sobre candidatos.")
        return

    st.subheader("Cantidad de candidatos por relación")

    agrupacion = (
        datos_candidatos.groupby("cantidad_candidatos")
        .size()
        .reset_index(name="cantidad")
        .sort_values("cantidad_candidatos")
    )

    agrupacion["cantidad_candidatos"] = (
        agrupacion["cantidad_candidatos"].astype(str)
    )

    figura = px.bar(
        agrupacion,
        x="cantidad_candidatos",
        y="cantidad",
        labels={
            "cantidad_candidatos": "Candidatos USGS",
            "cantidad": "Cantidad de relaciones"
        }
    )

    figura.update_layout(
        height=450
    )

    st.plotly_chart(
        figura,
        use_container_width=True
    )


def mostrar_estadisticas_integracion(
    dataframe: pd.DataFrame
) -> None:
    """Muestra los análisis estadísticos de la integración."""

    if dataframe.empty:
        st.warning(
            "No hay relaciones que coincidan con los filtros."
        )
        return

    mostrar_distribucion_magnitudes(dataframe)

    st.divider()

    mostrar_distribucion_distancias(dataframe)

    st.divider()

    mostrar_cantidad_candidatos(dataframe)
