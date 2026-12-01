
"""Funciones para evaluar la calidad de los datos volcánicos."""

import pandas as pd


def analizar_calidad_volcanes(
    dataframe: pd.DataFrame
) -> pd.DataFrame:
    """Detecta inconsistencias en los registros volcánicos."""

    observaciones = {
        "Identificadores de volcán faltantes": (
            dataframe["volcano_id"].isna()
        ),

        "Identificadores de erupción faltantes": (
            dataframe["eruption_id"].isna()
        ),

        "Identificadores de erupción duplicados": (
            dataframe["eruption_id"].duplicated(keep=False)
        ),

        "Años de inicio faltantes": (
            dataframe["start_year"].isna()
        ),

        "Años anteriores a 1950": (
            dataframe["start_year"] < 1950
        ),

        "VEI fuera de rango": (
            dataframe["vei"].notna()
            & ~dataframe["vei"].between(0, 8)
        ),

        "Latitudes faltantes o fuera de rango": (
            dataframe["latitude"].isna()
            | ~dataframe["latitude"].between(-90, 90)
        ),

        "Longitudes faltantes o fuera de rango": (
            dataframe["longitude"].isna()
            | ~dataframe["longitude"].between(-180, 180)
        )
    }

    dataframe_observaciones = pd.DataFrame(
        observaciones,
        index=dataframe.index
    )

    return dataframe_observaciones
