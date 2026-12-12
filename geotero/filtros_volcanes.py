
"""Funciones para filtrar los datos de erupciones volcánicas."""

import pandas as pd
import streamlit as st


def aplicar_filtros_volcanes(
    dataframe: pd.DataFrame
) -> pd.DataFrame:
    """Permite seleccionar período, VEI y volcanes."""
    st.sidebar.header("Filtros")

    anio_minimo = int(dataframe["start_year"].min())
    anio_maximo = int(dataframe["start_year"].max())

    rango_anios = st.sidebar.slider(
        "Período histórico",
        min_value=anio_minimo,
        max_value=anio_maximo,
        value=(anio_minimo, anio_maximo)
    )

    rango_vei = st.sidebar.slider(
        "Índice de explosividad (VEI)",
        min_value=0,
        max_value=8,
        value=(0, 8),
        step=1
    )

    incluir_vei_faltante = st.sidebar.checkbox(
        "Incluir registros sin dato de VEI",
        value=True
    )

    volcanes = sorted(
        dataframe["volcano_name"].dropna().unique().tolist()
    )

    volcanes_seleccionados = st.sidebar.multiselect(
        "Volcanes",
        options=volcanes,
        default=[],
        placeholder="Todos los volcanes"
    )

    # Seleccionar registros según el rango de VEI.
    filtro_vei = dataframe["vei"].between(
        rango_vei[0],
        rango_vei[1]
    )

    # Incluir los registros cuyo VEI no está informado.
    if incluir_vei_faltante:
        filtro_vei = (
            filtro_vei
            | dataframe["vei"].isna()
        )

    # Aplicar los filtros de período histórico y VEI.
    dataframe_filtrado = dataframe[
        (dataframe["start_year"] >= rango_anios[0])
        & (dataframe["start_year"] <= rango_anios[1])
        & filtro_vei
    ]

    # Aplicar el filtro por nombre si se seleccionaron volcanes.
    if volcanes_seleccionados:
        dataframe_filtrado = dataframe_filtrado[
            dataframe_filtrado["volcano_name"].isin(
                volcanes_seleccionados
            )
        ]

    st.sidebar.divider()

    st.sidebar.metric(
        "Erupciones seleccionadas",
        f"{len(dataframe_filtrado):,}"
    )

    return dataframe_filtrado
