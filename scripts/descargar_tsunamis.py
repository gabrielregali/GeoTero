
"""Consulta y descarga de datos de tsunamis de NOAA."""

import json
from pathlib import Path
import pandas as pd
import requests

# Servicio oficial de datos de tsunamis de NOAA.
URL_API = (
    "https://www.ngdc.noaa.gov/"
    "hazel/hazard-service/api/v1/tsunamis/events"
)


COLUMNAS_TSUNAMIS = [
    "id",
    "year",
    "month",
    "day",
    "eventValidity",
    "causeCode",
    "eqMagnitude",
    "eqDepth",
    "earthquakeEventId",
    "country",
    "locationName",
    "latitude",
    "longitude",
    "maxWaterHeight",
    "deathsTotal",
    "injuriesTotal",
    "damageMillionsDollarsTotal"
]

# Ubicación de los archivos del proyecto.
RUTA_PROYECTO = Path(__file__).resolve().parent.parent

RUTA_JSON = (
    RUTA_PROYECTO
    / "data"
    / "raw"
    / "tsunamis_1950.json"
)

RUTA_CSV_COMPLETO = (
    RUTA_PROYECTO
    / "data"
    / "processed"
    / "tsunamis_completo_1950.csv"
)

RUTA_CSV_FILTRADO = (
    RUTA_PROYECTO
    / "data"
    / "processed"
    / "tsunamis_1950.csv"
)


def consultar_tsunamis() -> list:
    """
    Consulta los eventos de tsunamis desde 1950 en NOAA.

    Returns:
        Lista con los registros recibidos.

    Raises:
        RuntimeError: Si ocurre un problema durante la consulta.
    """
    print("Consultando eventos de tsunamis en NOAA...")

    registros = []
    pagina = 1
    total_paginas = 1

    try:
        while pagina <= total_paginas:

            parametros = {
                "minYear": 1950,
                "page": pagina
            }

            respuesta = requests.get(
                URL_API,
                params=parametros,
                timeout=60
            )

            respuesta.raise_for_status()

            datos = respuesta.json()

            if not isinstance(datos, dict):
                raise RuntimeError(
                    "La respuesta de NOAA no tiene el formato esperado."
                )

            if "items" not in datos or "totalPages" not in datos:
                raise RuntimeError(
                    "La respuesta de NOAA no contiene los datos esperados."
                )

            eventos = datos["items"]

            if not isinstance(eventos, list):
                raise RuntimeError(
                    "Los registros recibidos no tienen el formato esperado."
                )

            registros.extend(eventos)

            total_paginas = datos["totalPages"]

            print(
                f"Página {pagina} de {total_paginas} descargada"
            )

            pagina += 1

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"No se pudieron consultar los datos de NOAA: {error}"
        ) from error

    except ValueError as error:
        raise RuntimeError(
            "NOAA no devolvió una respuesta JSON válida."
        ) from error

    print(f"\nEventos recibidos: {len(registros)}")

    return registros


def guardar_datos_originales(registros: list) -> None:
    """Guarda los registros originales recibidos de NOAA."""
    datos = {
        "totalItems": len(registros),
        "items": registros
    }

    try:
        RUTA_JSON.parent.mkdir(parents=True, exist_ok=True)

        with open(RUTA_JSON, "w", encoding="utf-8") as archivo:
            json.dump(
                datos,
                archivo,
                indent=4,
                ensure_ascii=False
            )

    except (OSError, TypeError, ValueError) as error:
        raise RuntimeError(
            f"No se pudieron guardar los datos originales: {error}"
        ) from error


def convertir_a_dataframe(registros: list) -> pd.DataFrame:
    """
    Convierte los registros de NOAA en un DataFrame.

    Returns:
        DataFrame con las columnas seleccionadas.
    """
    dataframe = pd.DataFrame(
        registros,
        columns=COLUMNAS_TSUNAMIS
    )

    return dataframe


def filtrar_tsunamis(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Selecciona los eventos probables y definitivos.

    Returns:
        DataFrame con eventos de validez 3 o 4.
    """
    dataframe_filtrado = dataframe[
        dataframe["eventValidity"].isin([3, 4])
    ].copy()

    return dataframe_filtrado


def guardar_dataframes(
    dataframe: pd.DataFrame,
    dataframe_filtrado: pd.DataFrame
) -> None:
    """Guarda los históricos completos y filtrados de tsunamis."""
    try:
        RUTA_CSV_COMPLETO.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        dataframe.to_csv(
            RUTA_CSV_COMPLETO,
            index=False,
            encoding="utf-8"
        )

        dataframe_filtrado.to_csv(
            RUTA_CSV_FILTRADO,
            index=False,
            encoding="utf-8"
        )

    except (OSError, ValueError) as error:
        raise RuntimeError(
            f"No se pudieron guardar los históricos de tsunamis: {error}"
        ) from error


if __name__ == "__main__":

    registros = consultar_tsunamis()

    guardar_datos_originales(registros)

    dataframe = convertir_a_dataframe(registros)

    dataframe_filtrado = filtrar_tsunamis(dataframe)

    guardar_dataframes(dataframe, dataframe_filtrado)

    print("\nHistóricos guardados correctamente.")
    print(f"Histórico completo: {len(dataframe)} registros")
    print(f"Histórico filtrado: {len(dataframe_filtrado)} registros")
    print(f"JSON: {RUTA_JSON}")
    print(f"CSV completo: {RUTA_CSV_COMPLETO}")
    print(f"CSV filtrado: {RUTA_CSV_FILTRADO}")
