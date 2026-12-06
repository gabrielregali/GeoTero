
"""Verificación del histórico de erupciones volcánicas."""


import pandas as pd
from geotero.volcanes import cargar_volcanes

# Columnas que debe contener el histórico.
COLUMNAS_ESPERADAS = [
    "volcano_id",
    "volcano_name",
    "eruption_id",
    "activity_type",
    "vei",
    "activity_area",
    "start_evidence_method",
    "start_year",
    "start_month",
    "start_day",
    "end_year",
    "end_month",
    "end_day",
    "longitude",
    "latitude"
]


def verificar_historico() -> None:
    """Comprueba la estructura y cantidad de registros del histórico."""
    dataframe = cargar_volcanes()

    print("VERIFICACIÓN DEL HISTÓRICO DE VOLCANES")
    print("--------------------------------------")

    print(f"Cantidad de registros: {len(dataframe)}")
    print(f"Cantidad de columnas: {len(dataframe.columns)}")

    print("\n¿Las columnas son correctas?")
    print(dataframe.columns.tolist() == COLUMNAS_ESPERADAS)

    print("\nPrimeros registros:")
    print(dataframe.head())
    print("\nVerificación de identificadores:")

    print(
        "Identificadores de erupción duplicados:",
        dataframe["eruption_id"].duplicated().sum()
    )

    print(
        "Identificadores de volcán faltantes:",
        dataframe["volcano_id"].isna().sum()
    )

    print(
        "Identificadores de erupción faltantes:",
        dataframe["eruption_id"].isna().sum()
    )

    print("\nVerificación de coordenadas:")

    print(
        "Latitudes faltantes:",
        dataframe["latitude"].isna().sum()
    )

    print(
        "Longitudes faltantes:",
        dataframe["longitude"].isna().sum()
    )

    print(
        "Latitudes fuera de rango:",
        (
            (dataframe["latitude"] < -90)
            | (dataframe["latitude"] > 90)
        ).sum()
    )

    print(
        "Longitudes fuera de rango:",
        (
            (dataframe["longitude"] < -180)
            | (dataframe["longitude"] > 180)
        ).sum()
    )

    print("\nVerificación de fechas:")

    print(
        "Años anteriores a 1950:",
        (dataframe["start_year"] < 1950).sum()
    )

    print(
        "Meses de inicio inválidos:",
        (
            (dataframe["start_month"] < 1)
            | (dataframe["start_month"] > 12)
        ).sum()
    )

    print(
        "Días de inicio inválidos:",
        (
            (dataframe["start_day"] < 1)
            | (dataframe["start_day"] > 31)
        ).sum()
    )

    print(
        "Fechas de finalización incompletas:",
        dataframe["end_year"].isna().sum()
    )


if __name__ == "__main__":
    verificar_historico()
