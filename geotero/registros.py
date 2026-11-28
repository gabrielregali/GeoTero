
"""Funciones para explorar los registros individuales de terremotos."""

import pandas as pd
import streamlit as st


def mostrar_tabla(dataframe: pd.DataFrame) -> None:
    """Muestra, ordena y permite descargar registros de terremotos."""

    st.subheader("Explorador de terremotos")

    if dataframe.empty:
        st.info("No hay terremotos que coincidan con los filtros.")
        return

    # Opciones de ordenamiento.
    criterios = {
        "Más recientes": "fecha_hora",
        "Mayor magnitud": "magnitud",
        "Menor magnitud": "magnitud",
        "Mayor profundidad": "profundidad_km",
        "Menor profundidad": "profundidad_km"
    }

    criterio_seleccionado = st.selectbox(
        "Ordenar registros por",
        options=list(criterios.keys())
    )

    # Determinar el sentido del ordenamiento.
    orden_descendente = criterio_seleccionado in [
        "Más recientes",
        "Mayor magnitud",
        "Mayor profundidad"
    ]

    columna_ordenamiento = criterios[criterio_seleccionado]

    # Ordenar todos los registros antes de limitar la tabla.
    datos_ordenados = dataframe.sort_values(
        by=columna_ordenamiento,
        ascending=not orden_descendente,
        na_position="last"
    )

    columnas = [
        "fecha_hora",
        "magnitud",
        "profundidad_km",
        "ubicacion",
        "latitud",
        "longitud"
    ]

    # Preparar los registros visibles.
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
        "La tabla muestra hasta 100 registros y 6 columnas."
    )

    st.markdown("**Descarga CSV**")

    st.caption(
        "Se aplicarán los filtros seleccionados y se exportarán "
        "todos los registros coincidentes, con sus 20 columnas."
    )

    # Preparar la descarga de todos los registros filtrados.
    datos_csv = datos_ordenados.to_csv(
        index=False,
        encoding="utf-8-sig"
    )

    st.download_button(
        label="Descargar todos los registros (CSV)",
        data=datos_csv,
        file_name="geotero_terremotos.csv",
        mime="text/csv"
    )
