
"""Funciones para filtrar los datos de tsunamis."""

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


def aplicar_filtros_tsunamis(
    dataframe: pd.DataFrame
) -> pd.DataFrame:
    """Permite seleccionar período, país, causa y altura de ola."""
    st.sidebar.header("Filtros")

    # Selección del período histórico.
    anio_minimo = int(dataframe["year"].min())
    anio_maximo = int(dataframe["year"].max())

    rango_anios = st.sidebar.slider(
        "Período histórico",
        min_value=anio_minimo,
        max_value=anio_maximo,
        value=(anio_minimo, anio_maximo)
    )

    # Selección de países.
    paises = sorted(
        dataframe["country"].dropna().unique().tolist()
    )

    paises_seleccionados = st.sidebar.multiselect(
        "Países",
        options=paises,
        default=[],
        placeholder="Todos los países"
    )

    # Selección de causas.
    codigos_causa = sorted(
        dataframe["causeCode"].dropna().unique().tolist()
    )

    causas_disponibles = {}

    for codigo in codigos_causa:
        if codigo in CAUSAS_TSUNAMIS:
            causa = CAUSAS_TSUNAMIS[codigo]
            causas_disponibles[causa] = codigo

    causas_seleccionadas = st.sidebar.multiselect(
        "Causa del tsunami",
        options=list(causas_disponibles.keys()),
        default=[],
        placeholder="Todas las causas"
    )

    codigos_seleccionados = []

    for causa in causas_seleccionadas:
        codigo = causas_disponibles[causa]
        codigos_seleccionados.append(codigo)

    # Selección del rango de altura de ola.
    alturas_validas = dataframe["maxWaterHeight"].dropna()

    if not alturas_validas.empty:

        altura_minima = float(alturas_validas.min())
        altura_maxima = float(alturas_validas.max())

        if altura_minima < altura_maxima:
            rango_altura = st.sidebar.slider(
                "Altura máxima de ola (metros)",
                min_value=altura_minima,
                max_value=altura_maxima,
                value=(altura_minima, altura_maxima)
            )

            incluir_altura_faltante = st.sidebar.checkbox(
                "Incluir eventos sin dato de altura",
                value=True
            )

            filtro_altura = dataframe["maxWaterHeight"].between(
                rango_altura[0],
                rango_altura[1]
            )

            if incluir_altura_faltante:
                filtro_altura = (
                    filtro_altura
                    | dataframe["maxWaterHeight"].isna()
                )

        else:
            filtro_altura = pd.Series(
                True,
                index=dataframe.index
            )

    else:
        filtro_altura = pd.Series(
            True,
            index=dataframe.index
        )

    # Aplicar el filtro por período histórico y altura.
    dataframe_filtrado = dataframe[
        (dataframe["year"] >= rango_anios[0])
        & (dataframe["year"] <= rango_anios[1])
        & filtro_altura
    ]

    # Aplicar el filtro por país si se seleccionaron países.
    if paises_seleccionados:
        dataframe_filtrado = dataframe_filtrado[
            dataframe_filtrado["country"].isin(
                paises_seleccionados
            )
        ]

    # Aplicar el filtro por causa si se seleccionaron causas.
    if codigos_seleccionados:
        dataframe_filtrado = dataframe_filtrado[
            dataframe_filtrado["causeCode"].isin(
                codigos_seleccionados
            )
        ]

    st.sidebar.divider()

    st.sidebar.metric(
        "Eventos seleccionados",
        f"{len(dataframe_filtrado):,}"
    )

    return dataframe_filtrado
