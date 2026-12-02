
"""Funciones para explorar los registros individuales de tsunamis."""

import pandas as pd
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


def mostrar_registros_tsunamis(
    dataframe: pd.DataFrame
) -> None:
    """Muestra, ordena y permite descargar registros de tsunamis."""

    st.subheader("Explorador de tsunamis")

    if dataframe.empty:
        st.info("No hay tsunamis que coincidan con los filtros.")
        return

    # Opciones de ordenamiento.
    criterios = {
        "Año más reciente": "year",
        "Año más antiguo": "year",
        "Mayor altura de ola": "maxWaterHeight",
        "Menor altura de ola": "maxWaterHeight",
        "Mayor magnitud sísmica": "eqMagnitude",
        "Menor magnitud sísmica": "eqMagnitude",
        "País": "country",
        "Ubicación": "locationName"
    }

    criterio_seleccionado = st.selectbox(
        "Ordenar registros por",
        options=list(criterios.keys())
    )

    # Determinar el sentido del ordenamiento.
    orden_descendente = criterio_seleccionado in [
        "Año más reciente",
        "Mayor altura de ola",
        "Mayor magnitud sísmica"
    ]

    columna_ordenamiento = criterios[criterio_seleccionado]

    # Ordenar los registros.
    datos_ordenados = dataframe.sort_values(
        by=columna_ordenamiento,
        ascending=not orden_descendente,
        na_position="last"
    )

    # Preparar los datos visibles.
    datos_visibles = datos_ordenados.copy()

    datos_visibles["causa"] = datos_visibles["causeCode"].map(
        CAUSAS_TSUNAMIS
    )

    columnas = [
        "id",
        "year",
        "month",
        "day",
        "country",
        "locationName",
        "causa",
        "maxWaterHeight",
        "eqMagnitude"
    ]

    datos_visibles = datos_visibles[columnas].head(100)

    columna1, columna2 = st.columns(2)

    columna1.metric(
        "Registros disponibles",
        f"{len(dataframe):,}"
    )

    columna2.metric(
        "Registros mostrados",
        f"{len(datos_visibles):,}"
    )

    st.dataframe(
        datos_visibles,
        hide_index=True,
        use_container_width=True
    )

    st.caption(
        "La tabla muestra hasta 100 registros y 9 columnas."
    )

    st.markdown("**Descarga CSV**")

    st.caption(
        "Se aplicarán los filtros seleccionados y se exportarán "
        "todos los registros coincidentes, con sus 17 columnas."
    )

    # Preparar la descarga de todos los registros filtrados.
    datos_csv = datos_ordenados.to_csv(
        index=False,
        encoding="utf-8-sig"
    )

    st.download_button(
        label="Descargar todos los registros (CSV)",
        data=datos_csv,
        file_name="geotero_tsunamis.csv",
        mime="text/csv"
    )
