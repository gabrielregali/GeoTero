
"""Funciones para analizar estadísticamente las erupciones volcánicas."""

import pandas as pd
import streamlit as st
import plotly.express as px

def mostrar_distribucion_vei(
    dataframe: pd.DataFrame
) -> None:
    """Muestra la cantidad de erupciones según su índice VEI."""

    datos_vei = dataframe.dropna(subset=["vei"])

    if datos_vei.empty:
        st.info("No hay valores VEI disponibles.")
        return

    st.subheader("Distribución por índice de explosividad (VEI)")

    agrupacion = (
        datos_vei.groupby("vei")
        .size()
        .reset_index(name="cantidad")
        .sort_values("vei")
    )

    st.bar_chart(
        agrupacion,
        x="vei",
        y="cantidad",
        x_label="Índice VEI",
        y_label="Cantidad de erupciones"
    )



def mostrar_volcanes_mas_activos(
    dataframe: pd.DataFrame
) -> None:
    """Muestra los volcanes con mayor cantidad de erupciones."""

    if dataframe.empty:
        st.info("No hay datos disponibles para mostrar.")
        return

    st.subheader("Volcanes con más erupciones registradas")

    agrupacion = (
        dataframe.groupby("volcano_name")
        .size()
        .reset_index(name="cantidad")
        .sort_values(
            "cantidad",
            ascending=False
        )
        .head(10)
    )

    figura = px.bar(
        agrupacion,
        x="cantidad",
        y="volcano_name",
        orientation="h",
        category_orders={
            "volcano_name": agrupacion["volcano_name"].tolist()
        },
        labels={
            "cantidad": "Cantidad de erupciones",
            "volcano_name": "Volcán"
        }
    )

    figura.update_layout(
        yaxis={"categoryorder": "total ascending"},
        height=450
    )

    st.plotly_chart(
        figura,
        use_container_width=True
    )
