
"""Funciones para mostrar el resumen general de tsunamis."""

import pandas as pd
import streamlit as st


def mostrar_indicadores_tsunamis(
    dataframe: pd.DataFrame
) -> None:
    """Muestra los principales indicadores de los tsunamis."""
    if dataframe.empty:
        st.warning(
            "No hay tsunamis que coincidan con los filtros."
        )
        return

    cantidad_eventos = len(dataframe)

    cantidad_paises = dataframe["country"].nunique()

    altura_maxima = dataframe["maxWaterHeight"].max()

    if pd.isna(altura_maxima):
        altura_maxima_texto = "Sin datos"
    else:
        altura_maxima_texto = f"{altura_maxima:,.1f} m"

    anio_minimo = dataframe["year"].min()
    anio_maximo = dataframe["year"].max()

    columna1, columna2, columna3, columna4 = st.columns(4)

    columna1.metric(
        "Eventos registrados",
        f"{cantidad_eventos:,}"
    )

    columna2.metric(
        "Países afectados",
        f"{cantidad_paises:,}"
    )

    columna3.metric(
        "Altura máxima de ola",
        altura_maxima_texto
    )

    columna4.metric(
        "Período histórico",
        f"{int(anio_minimo)} - {int(anio_maximo)}"
    )


def mostrar_evolucion_tsunamis(
    dataframe: pd.DataFrame
) -> None:
    """Muestra la evolución histórica de los tsunamis."""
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
        agrupacion = dataframe.groupby("year").size()
        columna_x = "year"
        etiqueta_x = "Año"

    else:
        dataframe = dataframe.copy()
        dataframe["decada"] = (
            dataframe["year"] // 10
        ) * 10

        agrupacion = dataframe.groupby("decada").size()
        columna_x = "decada"
        etiqueta_x = "Década"

    datos_grafico = agrupacion.reset_index(name="cantidad")

    st.bar_chart(
        datos_grafico,
        x=columna_x,
        y="cantidad",
        x_label=etiqueta_x,
        y_label="Cantidad de tsunamis"
    )
