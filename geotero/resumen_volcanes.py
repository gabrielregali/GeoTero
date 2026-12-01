
"""Funciones para mostrar el resumen general de volcanes."""

import pandas as pd
import streamlit as st


def mostrar_indicadores_volcanes(
    dataframe: pd.DataFrame
) -> None:
    """Muestra los principales indicadores de las erupciones."""

    if dataframe.empty:
        st.warning(
            "No hay erupciones que coincidan con los filtros."
        )
        return

    cantidad_erupciones = len(dataframe)

    cantidad_volcanes = dataframe["volcano_id"].nunique()

    vei_maximo = dataframe["vei"].max()

    vei_promedio = dataframe["vei"].mean()

    columna1, columna2, columna3, columna4 = st.columns(4)

    columna1.metric(
        "Erupciones registradas",
        f"{cantidad_erupciones:,}"
    )

    columna2.metric(
        "Volcanes diferentes",
        f"{cantidad_volcanes:,}"
    )

    columna3.metric(
        "VEI máximo",
        "Sin datos" if pd.isna(vei_maximo) else f"{vei_maximo:.0f}"
    )

    columna4.metric(
        "VEI promedio",
        "Sin datos" if pd.isna(vei_promedio) else f"{vei_promedio:.2f}"
    )


def mostrar_evolucion_volcanes(
    dataframe: pd.DataFrame
) -> None:
    """Muestra la evolución histórica de las erupciones."""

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
        agrupacion = dataframe.groupby("start_year").size()
        columna_x = "start_year"
        etiqueta_x = "Año"

    else:
        dataframe = dataframe.copy()
        dataframe["decada"] = (
            dataframe["start_year"] // 10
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
        y_label="Cantidad de erupciones"
    )
