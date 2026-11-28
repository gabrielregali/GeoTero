
"""Funciones para evaluar la calidad de los datos sísmicos."""

import pandas as pd


def analizar_calidad(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Detecta observaciones de calidad en los registros sísmicos."""

    observaciones = {
        "Identificadores faltantes": dataframe["id"].isna(),

        "Identificadores duplicados": dataframe["id"].duplicated(
            keep=False
        ),

        "Fechas faltantes": dataframe["fecha_hora"].isna(),

        "Magnitudes faltantes": dataframe["magnitud"].isna(),

        "Profundidades faltantes": dataframe["profundidad_km"].isna(),

        "Profundidades negativas": dataframe["profundidad_km"] < 0,

        "Latitudes faltantes o fuera de rango": (
            dataframe["latitud"].isna()
            | ~dataframe["latitud"].between(-90, 90)
        ),

        "Longitudes faltantes o fuera de rango": (
            dataframe["longitud"].isna()
            | ~dataframe["longitud"].between(-180, 180)
        ),

        "Ubicaciones faltantes": dataframe["ubicacion"].isna()
    }

    dataframe_observaciones = pd.DataFrame(
        observaciones,
        index=dataframe.index
    )

    return dataframe_observaciones
