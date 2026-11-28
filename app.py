
"""
GeoTero - Monitor de fenómenos naturales.

Primera versión funcional del módulo de terremotos.
"""

from pathlib import Path

import pandas as pd
import streamlit as st

from geotero.estadisticas import mostrar_estadisticas
from geotero.filtros import aplicar_filtros
from geotero.mapas import mostrar_mapa_terremotos
from geotero.registros import mostrar_tabla
from geotero.calidad import mostrar_calidad
from geotero.resumen import (
    mostrar_indicadores,
    mostrar_evolucion_anual
)


# Ruta del archivo histórico consolidado.
RUTA_DATOS = (
    Path(__file__).parent
    / "data"
    / "processed"
    / "terremotos_completo.csv"
)


@st.cache_data
def cargar_terremotos() -> pd.DataFrame:
    """Carga la base histórica consolidada de terremotos."""

    dataframe = pd.read_csv(RUTA_DATOS)

    dataframe["fecha_hora"] = pd.to_datetime(
        dataframe["fecha_hora"],
        utc=True
    )

    return dataframe


def mostrar_seccion(
    seccion: str,
    dataframe: pd.DataFrame
) -> None:
    """Muestra la sección seleccionada por el usuario."""

    if seccion == "Resumen":

        st.header("Resumen de terremotos")

        st.caption(
            "Panorama general del catálogo histórico del USGS."
        )

        mostrar_indicadores(dataframe)
        mostrar_evolucion_anual(dataframe)

    elif seccion == "Mapa":

        st.header("Exploración geográfica")

        st.caption(
            "Distribución mundial de los terremotos registrados."
        )

        mostrar_mapa_terremotos(dataframe)

    elif seccion == "Estadísticas":

        st.header("Análisis estadístico")

        st.caption(
            "Análisis descriptivo y distribución de los "
            "terremotos seleccionados."
        )

        mostrar_estadisticas(dataframe)

    elif seccion == "Registros":

        st.header("Registro de terremotos")

        st.caption(
            "Exploración de los eventos individuales del catálogo."
        )

        mostrar_tabla(dataframe)

    elif seccion == "Calidad de datos":

        st.header("Calidad de datos")

        st.caption(
            "Controles de integridad y consistencia "
            "de los registros seleccionados."
        )

        mostrar_calidad(dataframe)


def main() -> None:
    """Configura y muestra la aplicación GeoTero."""

    st.set_page_config(
        page_title="GeoTero",
        page_icon="🌎",
        layout="wide"
    )

    # Encabezado principal.
    st.title("🌎 GeoTero")

    st.subheader(
        "El mundo está en movimiento. Nosotros lo observamos."
    )

    st.write(
        "Plataforma de monitoreo y análisis de fenómenos naturales."
    )

    # Comprobar que exista la base histórica.
    if not RUTA_DATOS.exists():
        st.error(
            "No se encontró la base histórica de terremotos."
        )
        st.stop()

    # Cargar los datos históricos.
    dataframe = cargar_terremotos()

    # Aplicar filtros generales.
    dataframe_filtrado = aplicar_filtros(dataframe)

    # Seleccionar la sección de la aplicación.
    seccion = st.radio(
        "Explorar GeoTero",
        [
            "Resumen",
            "Mapa",
            "Estadísticas",
            "Registros",
            "Calidad de datos"
        ],
        horizontal=True,
        label_visibility="collapsed"
    )

    st.divider()

    # Mostrar la sección seleccionada.
    mostrar_seccion(seccion, dataframe_filtrado)


if __name__ == "__main__":
    main()

