
"""Funciones para trabajar con los datos de tsunamis de GeoTero."""

from pathlib import Path

import pandas as pd
import streamlit as st


# Ubicación del histórico procesado.
RUTA_HISTORICO = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "processed"
    / "tsunamis_1950.csv"
)


@st.cache_data
def cargar_tsunamis() -> pd.DataFrame:
    """Carga el histórico de tsunamis.

    Returns:
        DataFrame con los eventos de tsunamis.

    Raises:
        FileNotFoundError: Si no se encuentra el histórico.
        RuntimeError: Si ocurre un error durante la lectura.
    """
    try:
        dataframe = pd.read_csv(RUTA_HISTORICO)

    except FileNotFoundError as error:
        raise FileNotFoundError(
            "No se encontró el histórico de tsunamis."
        ) from error

    except (OSError, ValueError) as error:
        raise RuntimeError(
            f"No se pudo leer el histórico de tsunamis: {error}"
        ) from error

    return dataframe
