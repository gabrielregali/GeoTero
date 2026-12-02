
"""Funciones para analizar estadísticamente los tsunamis."""

import pandas as pd
import plotly.express as px
import streamlit as st


# Traducción de los códigos de causas de NOAA.
CAUSAS_TSUNAMIS = {
    0: "Desconocida",
    1: "Terremoto",
    2: "Terremoto cuestionable",
    3: "Terremoto y deslizamiento",
    4: "Volcán y terremoto",
    5: "Volcán, terremoto y deslizamiento",
    6: "Volcán",
    7: "Volcán y deslizamiento",
    8: "Deslizamiento",
    9: "Meteorológica",
    10: "Explosión"
}


def mostrar_distribucion_causas(
    dataframe: pd.DataFrame
) -> None:
    """Muestra la cantidad de tsunamis según su causa."""

    datos_causas = dataframe.dropna(
        subset=["causeCode"]
    ).copy()

    if datos_causas.empty:
        st.info("No hay datos disponibles sobre las causas.")
        return

    st.subheader("Distribución por causa")

    datos_causas["causa"] = datos_causas["causeCode"].map(
        CAUSAS_TSUNAMIS
    )

    agrupacion = (
        datos_causas.groupby("causa")
        .size()
        .reset_index(name="cantidad")
        .sort_values("cantidad", ascending=False)
    )

    figura = px.bar(
        agrupacion,
        x="cantidad",
        y="causa",
        orientation="h",
        labels={
            "cantidad": "Cantidad de tsunamis",
            "causa": "Causa"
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


def mostrar_distribucion_alturas(
    dataframe: pd.DataFrame
) -> None:
    """Muestra la distribución de las alturas máximas de ola."""

    datos_alturas = dataframe.dropna(
        subset=["maxWaterHeight"]
    )

    if datos_alturas.empty:
        st.info("No hay datos disponibles sobre alturas de ola.")
        return

    st.subheader("Distribución de alturas máximas de ola")

    figura = px.histogram(
        datos_alturas,
        x="maxWaterHeight",
        nbins=20,
        labels={
            "maxWaterHeight": "Altura máxima de ola (metros)",
            "count": "Cantidad de eventos"
        }
    )

    figura.update_layout(
        height=450,
        yaxis_title="Cantidad de eventos"
    )

    st.plotly_chart(
        figura,
        use_container_width=True
    )

    st.caption(
        f"Se muestran {len(datos_alturas):,} eventos con "
        "altura máxima informada. Los valores faltantes "
        "no se incluyen en el gráfico."
    )
