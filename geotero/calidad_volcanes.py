
"""Funciones para mostrar la calidad de los datos volcánicos."""

import pandas as pd
import streamlit as st

from geotero.analisis_calidad_volcanes import analizar_calidad_volcanes


def mostrar_calidad_volcanes(
    dataframe: pd.DataFrame
) -> None:
    """Muestra los resultados del análisis de calidad volcánico."""
    st.subheader("Calidad de los datos")

    if dataframe.empty:
        st.info("No hay datos disponibles para analizar.")
        return

    observaciones = analizar_calidad_volcanes(dataframe)

    cantidad_registros = len(dataframe)

    cantidad_duplicados = observaciones[
        "Identificadores de erupción duplicados"
    ].sum()

    cantidad_coordenadas_invalidas = (
        observaciones["Latitudes faltantes o fuera de rango"]
        | observaciones["Longitudes faltantes o fuera de rango"]
    ).sum()

    cantidad_anios_faltantes = observaciones[
        "Años de inicio faltantes"
    ].sum()

    columna1, columna2 = st.columns(2)

    columna1.metric(
        "Erupciones analizadas",
        f"{cantidad_registros:,}"
    )

    columna2.metric(
        "Identificadores duplicados",
        f"{cantidad_duplicados:,}"
    )

    columna3, columna4 = st.columns(2)

    columna3.metric(
        "Registros con coordenadas inválidas",
        f"{cantidad_coordenadas_invalidas:,}"
    )

    columna4.metric(
        "Años de inicio faltantes",
        f"{cantidad_anios_faltantes:,}"
    )

    st.divider()

    st.subheader("Información faltante del catálogo")

    # Identificar los registros que tienen información faltante.
    datos_faltantes = {
        "VEI faltante": dataframe["vei"].isna(),

        "Área de actividad faltante": (
            dataframe["activity_area"].isna()
        ),

        "Método de evidencia faltante": (
            dataframe["start_evidence_method"].isna()
        ),

        "Día de inicio faltante": (
            dataframe["start_day"].isna()
        ),

        "Fecha de finalización incompleta": (
            dataframe[
                ["end_year", "end_month", "end_day"]
            ].isna().any(axis=1)
        )
    }

    campos_faltantes = []
    cantidades_faltantes = []

    for nombre, mascara in datos_faltantes.items():
        campos_faltantes.append(nombre)
        cantidades_faltantes.append(mascara.sum())

    resumen_faltantes = pd.DataFrame({
        "Campo": campos_faltantes,
        "Registros faltantes": cantidades_faltantes
    })

    st.dataframe(
        resumen_faltantes,
        hide_index=True,
        use_container_width=True
    )

    st.caption(
        "Los valores faltantes representan información "
        "no proporcionada por el catálogo Smithsonian. "
        "No se reemplazan por cero."
    )

    st.divider()

    st.subheader("Detalle de observaciones")

    # Preparar las observaciones disponibles para consultar.
    opciones_observaciones = {}

    for nombre, mascara in datos_faltantes.items():
        if mascara.any():
            opciones_observaciones[nombre] = mascara

    for nombre in observaciones.columns:
        mascara = observaciones[nombre]

        if mascara.any():
            opciones_observaciones[nombre] = mascara

    if not opciones_observaciones:
        st.success(
            "No se detectaron inconsistencias ni "
            "campos faltantes en los registros seleccionados."
        )
        return

    tipo_seleccionado = st.selectbox(
        "Seleccionar tipo de observación",
        options=list(opciones_observaciones.keys())
    )

    registros_observados = dataframe[
        opciones_observaciones[tipo_seleccionado]
    ].copy()

    registros_observados["observacion"] = tipo_seleccionado

    st.write(
        f"Registros encontrados: "
        f"**{len(registros_observados):,}**"
    )

    st.dataframe(
        registros_observados,
        hide_index=True,
        use_container_width=True
    )

    archivo_csv = registros_observados.to_csv(
        index=False,
        encoding="utf-8-sig"
    )

    st.download_button(
        label="Descargar registros observados en CSV",
        data=archivo_csv,
        file_name="geotero_calidad_volcanes.csv",
        mime="text/csv"
    )
