
"""Funciones para explorar los registros de integración."""

import pandas as pd
import streamlit as st


def mostrar_registros_integracion(
    dataframe: pd.DataFrame
) -> None:
    """Muestra, ordena y permite descargar las relaciones."""

    st.subheader("Explorador de relaciones")

    if dataframe.empty:
        st.info("No hay relaciones que coincidan con los filtros.")
        return

    # Opciones de ordenamiento.
    criterios = {
        "Año más reciente": "tsunami_anio",
        "Año más antiguo": "tsunami_anio",
        "Mayor magnitud": "magnitud_usgs",
        "Menor magnitud": "magnitud_usgs",
        "Mayor distancia NOAA-USGS": "distancia_km",
        "Menor distancia NOAA-USGS": "distancia_km",
        "Mayor cantidad de candidatos": "cantidad_candidatos",
        "País": "tsunami_pais"
    }

    criterio_seleccionado = st.selectbox(
        "Ordenar registros por",
        options=list(criterios.keys())
    )

    # Determinar el sentido del ordenamiento.
    orden_descendente = criterio_seleccionado in [
        "Año más reciente",
        "Mayor magnitud",
        "Mayor distancia NOAA-USGS",
        "Mayor cantidad de candidatos"
    ]

    columna_ordenamiento = criterios[criterio_seleccionado]

    # Ordenar los registros.
    datos_ordenados = dataframe.sort_values(
        by=columna_ordenamiento,
        ascending=not orden_descendente,
        na_position="last"
    )

    # Preparar los datos visibles.
    columnas = [
        "tsunami_id",
        "tsunami_anio",
        "tsunami_pais",
        "tsunami_ubicacion",
        "usgs_id",
        "magnitud_usgs",
        "distancia_km",
        "diferencia_horas",
        "cantidad_candidatos"
    ]

    datos_visibles = datos_ordenados[columnas].head(100).copy()

    # Mejorar los nombres de las columnas.
    datos_visibles = datos_visibles.rename(
        columns={
            "tsunami_id": "ID tsunami NOAA",
            "tsunami_anio": "Año",
            "tsunami_pais": "País",
            "tsunami_ubicacion": "Ubicación tsunami",
            "usgs_id": "ID terremoto USGS",
            "magnitud_usgs": "Magnitud USGS",
            "distancia_km": "Distancia NOAA-USGS (km)",
            "diferencia_horas": "Diferencia temporal (h)",
            "cantidad_candidatos": "Candidatos USGS"
        }
    )

    columna1, columna2 = st.columns(2)

    columna1.metric(
        "Relaciones disponibles",
        f"{len(dataframe):,}"
    )

    columna2.metric(
        "Relaciones mostradas",
        f"{len(datos_visibles):,}"
    )

    st.dataframe(
        datos_visibles,
        hide_index=True,
        use_container_width=True
    )

    st.caption(
        "La tabla muestra hasta 100 relaciones y 9 columnas."
    )

    st.markdown("**Descarga CSV**")

    st.caption(
        "Se aplicarán los filtros seleccionados y se exportarán "
        "todas las relaciones coincidentes, con sus 34 columnas."
    )

    # Preparar la descarga de todas las relaciones filtradas.
    datos_csv = datos_ordenados.to_csv(
        index=False,
        encoding="utf-8-sig"
    )

    st.download_button(
        label="Descargar todas las relaciones (CSV)",
        data=datos_csv,
        file_name="geotero_integracion_terremotos_tsunamis.csv",
        mime="text/csv"
    )
