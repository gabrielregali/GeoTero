
"""Funciones para trabajar con los datos de integración de GeoTero."""

from pathlib import Path

import pandas as pd
import streamlit as st


# Ubicación del catálogo integrado.
RUTA_HISTORICO = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "processed"
    / "relaciones_terremotos_tsunamis.csv"
)


@st.cache_data
def cargar_integracion() -> pd.DataFrame:
    """Carga el catálogo de relaciones entre terremotos y tsunamis.

    Returns:
        DataFrame con las relaciones entre eventos NOAA y USGS.

    Raises:
        FileNotFoundError: Si no se encuentra el catálogo integrado.
        RuntimeError: Si ocurre un error durante la lectura.
    """
    try:
        dataframe = pd.read_csv(RUTA_HISTORICO)

    except FileNotFoundError as error:
        raise FileNotFoundError(
            "No se encontró el catálogo integrado de terremotos y tsunamis."
        ) from error

    except (OSError, ValueError) as error:
        raise RuntimeError(
            f"No se pudo leer el catálogo integrado: {error}"
        ) from error

    return dataframe
