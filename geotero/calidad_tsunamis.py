
"""Funciones para mostrar la calidad de los datos de tsunamis."""

import pandas as pd
import streamlit as st

from geotero.analisis_calidad_tsunamis import (
    analizar_calidad_tsunamis
)


def mostrar_calidad_tsunamis(
    dataframe: pd.DataFrame
) -> None:
    """Muestra los resultados del análisis de calidad de tsunamis."""

    st.subheader("Evaluación de calidad de los registros")

    if dataframe.empty:
        st.info("No hay registros para evaluar.")
        return

    observaciones = analizar_calidad_tsunamis(dataframe)

    # Cantidad de observaciones detectadas por control.
    resumen = observaciones.sum().astype(int)

    # Cantidad de registros que presentan al menos una observación.
    registros_observados = observaciones.any(axis=1).sum()

    columna1, columna2, columna3 = st.columns(3)

    columna1.metric(
        "Registros analizados",
        f"{len(dataframe):,}"
    )

    columna2.metric(
        "Registros con observaciones",
        f"{registros_observados:,}"
    )

    columna3.metric(
        "Controles realizados",
        f"{len(resumen):,}"
    )

    st.markdown("**Resultados por control**")

    resultados = resumen.reset_index()
    resultados.columns = ["Control", "Casos detectados"]

    st.dataframe(
        resultados,
        hide_index=True,
        use_container_width=True
    )

    # Mostrar los registros que presentan al menos una observación.
    if registros_observados > 0:
        st.markdown("**Registros con observaciones**")

        datos_observados = dataframe.loc[
            observaciones.any(axis=1)
        ].copy()

        st.dataframe(
            datos_observados,
            hide_index=True,
            use_container_width=True
        )
    else:
        st.success("No se detectaron inconsistencias en los registros.")

    st.caption(
        "Un mismo registro puede presentar más de una observación. "
        "Los datos faltantes no se consideran errores cuando "
        "corresponden a información histórica no disponible."
    )
