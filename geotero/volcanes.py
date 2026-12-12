
"""Funciones para trabajar con los datos volcánicos de GeoTero."""

from pathlib import Path

import pandas as pd
import streamlit as st


# Ubicación del histórico procesado.
RUTA_HISTORICO = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "processed"
    / "volcanes_1950.csv"
)


@st.cache_data
def cargar_volcanes() -> pd.DataFrame:
    """
    Carga el histórico de erupciones volcánicas.

    Returns:
        DataFrame con los registros de erupciones.

    Raises:
        FileNotFoundError: Si el histórico no existe.
        RuntimeError: Si ocurre un problema al leer el archivo.
    """
    try:
        dataframe = pd.read_csv(RUTA_HISTORICO)

    except FileNotFoundError as error:
        raise FileNotFoundError(
            "No se encontró el histórico de volcanes."
        ) from error

    except (OSError, ValueError) as error:
        raise RuntimeError(
            f"No se pudo leer el histórico de volcanes: {error}"
        ) from error

    return dataframe
