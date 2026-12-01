
"""Funciones para explorar los registros individuales de erupciones."""

import pandas as pd
import streamlit as st


def mostrar_registros_volcanes(
    dataframe: pd.DataFrame
) -> None:
    """Muestra, ordena y permite descargar registros de erupciones."""

    st.subheader("Explorador de erupciones volcánicas")

    if dataframe.empty:
        st.info("No hay erupciones que coincidan con los filtros.")
        return

    # Opciones de ordenamiento.
    criterios = {
        "Año más reciente": "start_year",
        "Año más antiguo": "start_year",
        "Mayor VEI": "vei",
        "Menor VEI": "vei",
        "Nombre del volcán": "volcano_name"
    }

    criterio_seleccionado = st.selectbox(
        "Ordenar registros por",
        options=list(criterios.keys())
    )

    # Determinar el sentido del ordenamiento.
    orden_descendente = criterio_seleccionado in [
        "Año más reciente",
        "Mayor VEI"
    ]

    columna_ordenamiento = criterios[criterio_seleccionado]

    # Ordenar los registros antes de limitar la tabla.
    datos_ordenados = dataframe.sort_values(
        by=columna_ordenamiento,
        ascending=not orden_descendente,
        na_position="last"
    )

    columnas = [
        "volcano_name",
        "start_year",
        "start_month",
        "start_day",
        "vei",
        "activity_area",
        "eruption_id",
        "latitude",
        "longitude"
    ]

    datos_visibles = datos_ordenados[columnas].head(100)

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
        "todos los registros coincidentes, con sus 15 columnas."
    )

    # Preparar la descarga de todos los registros filtrados.
    datos_csv = datos_ordenados.to_csv(
        index=False,
        encoding="utf-8-sig"
    )

    st.download_button(
        label="Descargar todos los registros (CSV)",
        data=datos_csv,
        file_name="geotero_erupciones_volcanicas.csv",
        mime="text/csv"
    )
