
"""Funciones para mostrar el resumen de la integración."""

import pandas as pd
import streamlit as st


def mostrar_indicadores_integracion(
    dataframe: pd.DataFrame
) -> None:
    """Muestra los principales indicadores de las relaciones."""
    if dataframe.empty:
        st.warning(
            "No hay relaciones que coincidan con los filtros."
        )
        return

    cantidad_relaciones = len(dataframe)

    cantidad_terremotos = dataframe["usgs_id"].nunique()

    cantidad_paises = dataframe["tsunami_pais"].nunique()

    distancia_promedio = dataframe["distancia_km"].mean()

    if pd.isna(distancia_promedio):
        distancia_promedio_texto = "Sin datos"
    else:
        distancia_promedio_texto = (
            f"{distancia_promedio:.2f} km"
        )

    columna1, columna2, columna3, columna4 = st.columns(4)

    columna1.metric(
        "Relaciones identificadas",
        f"{cantidad_relaciones:,}"
    )

    columna2.metric(
        "Terremotos relacionados",
        f"{cantidad_terremotos:,}"
    )

    columna3.metric(
        "Países registrados",
        f"{cantidad_paises:,}"
    )

    columna4.metric(
        "Distancia media NOAA-USGS",
        distancia_promedio_texto
    )

    st.caption(
        "La distancia media corresponde a la separación entre "
        "las ubicaciones de referencia de NOAA y USGS utilizadas "
        "para establecer las correspondencias."
    )


def mostrar_evolucion_integracion(
    dataframe: pd.DataFrame
) -> None:
    """Muestra la evolución histórica de las relaciones."""
    if dataframe.empty:
        st.info(
            "No hay datos disponibles para mostrar "
            "la evolución histórica."
        )
        return

    st.subheader("Evolución histórica")

    vista = st.radio(
        "Agrupar por:",
        options=["Por año", "Por década"],
        horizontal=True
    )

    if vista == "Por año":
        agrupacion = dataframe.groupby("tsunami_anio").size()
        columna_x = "tsunami_anio"
        etiqueta_x = "Año"

    else:
        datos = dataframe.copy()

        datos["decada"] = (
            datos["tsunami_anio"] // 10
        ) * 10

        agrupacion = datos.groupby("decada").size()
        columna_x = "decada"
        etiqueta_x = "Década"

    datos_grafico = agrupacion.reset_index(name="cantidad")

    st.bar_chart(
        datos_grafico,
        x=columna_x,
        y="cantidad",
        x_label=etiqueta_x,
        y_label="Cantidad de relaciones"
    )
