
"""Funciones para mostrar la calidad de las relaciones integradas."""

import pandas as pd
import streamlit as st

from geotero.analisis_calidad_integracion import (
    analizar_calidad_integracion
)


def mostrar_calidad_integracion(
    dataframe: pd.DataFrame
) -> None:
    """Analiza y muestra la calidad de las relaciones integradas."""

    st.subheader("Control de calidad de las relaciones")

    if dataframe.empty:
        st.info("No hay relaciones disponibles para analizar.")
        return

    # Ejecutar los controles de calidad.
    dataframe_observaciones = analizar_calidad_integracion(
        dataframe
    )

    mascara_observaciones = dataframe_observaciones.any(axis=1)

    registros_con_observaciones = int(
        mascara_observaciones.sum()
    )

    total_registros = len(dataframe)

    registros_sin_observaciones = (
        total_registros - registros_con_observaciones
    )

    porcentaje_sin_observaciones = (
        registros_sin_observaciones / total_registros * 100
    )

    # Mostrar indicadores generales.
    columna1, columna2, columna3 = st.columns(3)

    columna1.metric(
        "Relaciones analizadas",
        f"{total_registros:,}"
    )

    columna2.metric(
        "Con observaciones",
        f"{registros_con_observaciones:,}"
    )

    columna3.metric(
        "Sin observaciones",
        f"{registros_sin_observaciones:,}"
    )

    st.metric(
        "Relaciones sin observaciones (%)",
        f"{porcentaje_sin_observaciones:.2f}%"
    )

    st.divider()

    # Mostrar el detalle de los controles.
    st.markdown("**Detalle de los controles**")

    resultados = []

    for nombre in dataframe_observaciones.columns:
        cantidad = int(
            dataframe_observaciones[nombre].sum()
        )

        resultados.append({
            "Control": nombre,
            "Registros observados": cantidad
        })

    dataframe_resultados = pd.DataFrame(resultados)

    st.dataframe(
        dataframe_resultados,
        hide_index=True,
        use_container_width=True
    )

    st.divider()

    # Seleccionar los registros que se desean inspeccionar.
    st.markdown("**Explorador de registros observados**")

    opciones = [
        "Todos los registros observados"
    ]

    opciones.extend(dataframe_observaciones.columns)

    control_seleccionado = st.selectbox(
        "Seleccionar tipo de observación",
        options=opciones
    )

    if control_seleccionado == "Todos los registros observados":
        mascara_seleccionada = mascara_observaciones
    else:
        mascara_seleccionada = dataframe_observaciones[
            control_seleccionado
        ]

    # Preparar los registros y sus motivos.
    datos_detalle = dataframe.loc[
        mascara_seleccionada
    ].copy()

    datos_detalle["observaciones_detectadas"] = ""

    for nombre in dataframe_observaciones.columns:
        condicion = dataframe_observaciones[nombre]

        datos_detalle.loc[
            condicion & mascara_seleccionada,
            "observaciones_detectadas"
        ] += nombre + "; "

    if datos_detalle.empty:
        st.success(
            "No se encontraron registros con esta observación."
        )
        return

    # Mostrar una cantidad limitada de registros.
    datos_visibles = datos_detalle.head(100)

    columna1, columna2 = st.columns(2)

    columna1.metric(
        "Relaciones encontradas",
        f"{len(datos_detalle):,}"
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
        "Se muestran hasta 100 relaciones. La descarga incluye "
        "todos los registros encontrados y sus observaciones."
    )

    # Permitir descargar todos los registros observados.
    datos_csv = datos_detalle.to_csv(
        index=False,
        encoding="utf-8-sig"
    )

    st.download_button(
        label="Descargar registros observados (CSV)",
        data=datos_csv,
        file_name="geotero_calidad_integracion.csv",
        mime="text/csv"
    )

    st.caption(
        "Los candidatos múltiples se consideran casos que requieren "
        "revisión, no necesariamente errores. Una correspondencia "
        "única tampoco demuestra causalidad."
    )
