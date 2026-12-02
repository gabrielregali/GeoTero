
"""Funciones para evaluar la calidad de los datos de tsunamis."""

import pandas as pd


def analizar_calidad_tsunamis(
    dataframe: pd.DataFrame
) -> pd.DataFrame:
    """Detecta inconsistencias en los registros de tsunamis."""

    observaciones = {
        "Identificadores faltantes": (
            dataframe["id"].isna()
        ),

        "Identificadores duplicados": (
            dataframe["id"].duplicated(keep=False)
        ),

        "Años faltantes": (
            dataframe["year"].isna()
        ),

        "Años fuera del período": (
            dataframe["year"].notna()
            & ~dataframe["year"].between(1950, 2026)
        ),

        "Códigos de causa inválidos": (
            dataframe["causeCode"].notna()
            & ~dataframe["causeCode"].between(0, 10)
        ),

        "Latitudes faltantes o fuera de rango": (
            dataframe["latitude"].isna()
            | ~dataframe["latitude"].between(-90, 90)
        ),

        "Longitudes faltantes o fuera de rango": (
            dataframe["longitude"].isna()
            | ~dataframe["longitude"].between(-180, 180)
        ),

        "Alturas de ola negativas": (
            dataframe["maxWaterHeight"].notna()
            & (dataframe["maxWaterHeight"] < 0)
        )
    }

    dataframe_observaciones = pd.DataFrame(
        observaciones,
        index=dataframe.index
    )

    return dataframe_observaciones
