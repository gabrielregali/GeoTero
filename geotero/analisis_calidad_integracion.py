
"""Funciones para evaluar la calidad de las relaciones integradas."""

import pandas as pd


def analizar_calidad_integracion(
    dataframe: pd.DataFrame
) -> pd.DataFrame:
    """Detecta inconsistencias y casos que requieren revisión."""

    observaciones = {
        "Identificadores de tsunami faltantes": (
            dataframe["tsunami_id"].isna()
        ),

        "Identificadores NOAA faltantes": (
            dataframe["noaa_id"].isna()
        ),

        "Identificadores USGS faltantes": (
            dataframe["usgs_id"].isna()
        ),

        "Identificadores de tsunami duplicados": (
            dataframe["tsunami_id"].duplicated(keep=False)
        ),

        "Identificadores NOAA duplicados": (
            dataframe["noaa_id"].duplicated(keep=False)
        ),

        "Identificadores USGS asignados más de una vez": (
            dataframe["usgs_id"].duplicated(keep=False)
        ),

        "Años faltantes o fuera del período": (
            dataframe["tsunami_anio"].isna()
            | ~dataframe["tsunami_anio"].between(1950, 2026)
        ),

        "Magnitudes USGS faltantes": (
            dataframe["magnitud_usgs"].isna()
        ),

        "Magnitudes USGS fuera del rango": (
            dataframe["magnitud_usgs"].notna()
            & ~dataframe["magnitud_usgs"].between(5, 9.5)
        ),

        "Distancias faltantes o inválidas": (
            dataframe["distancia_km"].isna()
            | (dataframe["distancia_km"] < 0)
            | (dataframe["distancia_km"] > 100)
        ),

        "Diferencias temporales faltantes o inválidas": (
            dataframe["diferencia_horas"].isna()
            | (dataframe["diferencia_horas"].abs() > 1)
        ),

        "Diferencias de magnitud faltantes o inválidas": (
            dataframe["diferencia_magnitud"].isna()
            | (dataframe["diferencia_magnitud"].abs() > 1)
        ),

        "Cantidad de candidatos faltante o inválida": (
            dataframe["cantidad_candidatos"].isna()
            | (dataframe["cantidad_candidatos"] < 1)
        ),

        "Candidatos múltiples (requieren revisión)": (
            dataframe["cantidad_candidatos"] > 1
        ),

        "Coordenadas del tsunami faltantes o inválidas": (
            dataframe["tsunami_latitud"].isna()
            | ~dataframe["tsunami_latitud"].between(-90, 90)
            | dataframe["tsunami_longitud"].isna()
            | ~dataframe["tsunami_longitud"].between(-180, 180)
        ),

        "Coordenadas del terremoto faltantes o inválidas": (
            dataframe["terremoto_latitud"].isna()
            | ~dataframe["terremoto_latitud"].between(-90, 90)
            | dataframe["terremoto_longitud"].isna()
            | ~dataframe["terremoto_longitud"].between(-180, 180)
        )
    }

    dataframe_observaciones = pd.DataFrame(
        observaciones,
        index=dataframe.index
    )

    return dataframe_observaciones
