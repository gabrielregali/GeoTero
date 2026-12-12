
"""Consulta y descarga de datos volcánicos del Smithsonian."""

import requests
import pandas as pd
import json
from pathlib import Path

# Servicio oficial de datos del Smithsonian.
URL_GVP = (
    "https://webservices.volcano.si.edu/geoserver/GVP-VOTW/ows"
)

# Parámetros para consultar las erupciones volcánicas.
PARAMETROS_CONSULTA = {
    "service": "WFS",
    "version": "1.0.0",
    "request": "GetFeature",
    "typeName": "GVP-VOTW:Smithsonian_VOTW_Holocene_Eruptions",
    "outputFormat": "application/json",
    "CQL_FILTER": (
        "StartDateYear >= 1950 "
        "AND Activity_Type = 'Confirmed Eruption'"
    )
}


# Columnas que conservará el histórico de volcanes.
COLUMNAS_VOLCANES = [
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

# Directorio principal del proyecto.
RUTA_PROYECTO = Path(__file__).resolve().parent.parent

# Archivos originales y procesados.
RUTA_DATOS_ORIGINALES = (
    RUTA_PROYECTO / "data" / "raw" / "volcanes_1950.json"
)

RUTA_DATOS_PROCESADOS = (
    RUTA_PROYECTO / "data" / "processed" / "volcanes_1950.csv"
)


def convertir_a_dataframe(datos: dict) -> pd.DataFrame:
    """
    Convierte los registros del Smithsonian en un DataFrame.

    Args:
        datos: Diccionario recibido desde el Smithsonian.

    Returns:
        DataFrame con las erupciones volcánicas.
    """
    registros = []

    eventos = datos["features"]

    for evento in eventos:

        propiedades = evento["properties"]
        geometria = evento["geometry"]

        # Obtener las coordenadas geográficas.
        longitud = None
        latitud = None

        if geometria is not None:
            coordenadas = geometria["coordinates"]

            if coordenadas is not None:
                longitud = coordenadas[0]
                latitud = coordenadas[1]

        # Construir un registro con las columnas seleccionadas.
        registro = {
            "volcano_id": propiedades["Volcano_Number"],
            "volcano_name": propiedades["Volcano_Name"],
            "eruption_id": propiedades["Eruption_Number"],
            "activity_type": propiedades["Activity_Type"],
            "vei": propiedades["ExplosivityIndexMax"],
            "activity_area": propiedades["ActivityArea"],
            "start_evidence_method": propiedades["StartEvidenceMethod"],
            "start_year": propiedades["StartDateYear"],
            "start_month": propiedades["StartDateMonth"],
            "start_day": propiedades["StartDateDay"],
            "end_year": propiedades["EndDateYear"],
            "end_month": propiedades["EndDateMonth"],
            "end_day": propiedades["EndDateDay"],
            "longitude": longitud,
            "latitude": latitud
        }

        registros.append(registro)

    dataframe = pd.DataFrame(
        registros,
        columns=COLUMNAS_VOLCANES
    )

    return dataframe


def guardar_datos_originales(datos: dict) -> None:
    """
    Guarda la respuesta original del Smithsonian en formato JSON.

    Args:
        datos: Diccionario recibido desde el Smithsonian.

    Raises:
        RuntimeError: Si ocurre un problema al guardar el archivo.
    """
    try:
        # Crear la carpeta si todavía no existe.
        RUTA_DATOS_ORIGINALES.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Guardar los datos originales.
        with open(
            RUTA_DATOS_ORIGINALES,
            "w",
            encoding="utf-8"
        ) as archivo:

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

    print(f"\nDatos originales guardados en: {RUTA_DATOS_ORIGINALES}")


def guardar_dataframe(dataframe: pd.DataFrame) -> None:
    """
    Guarda el DataFrame de erupciones en formato CSV.

    Args:
        dataframe: Datos volcánicos procesados.

    Raises:
        RuntimeError: Si ocurre un problema al guardar el archivo.
    """
    try:
        # Crear la carpeta si todavía no existe.
        RUTA_DATOS_PROCESADOS.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Guardar el DataFrame.
        dataframe.to_csv(
            RUTA_DATOS_PROCESADOS,
            index=False,
            encoding="utf-8"
        )

    except (OSError, ValueError) as error:
        raise RuntimeError(
            f"No se pudo guardar el archivo CSV: {error}"
        ) from error

    print(f"\nHistórico procesado guardado en: {RUTA_DATOS_PROCESADOS}")


def consultar_erupciones() -> dict:
    """
    Consulta las erupciones volcánicas en el Smithsonian.

    Returns:
        Diccionario con los registros recibidos.

    Raises:
        RuntimeError: Si ocurre un problema durante la consulta.
    """
    print("Consultando erupciones volcánicas en el Smithsonian...")

    try:
        respuesta = requests.get(
            URL_GVP,
            params=PARAMETROS_CONSULTA,
            timeout=60
        )

        respuesta.raise_for_status()

        datos = respuesta.json()

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            f"No se pudo consultar el Smithsonian: {error}"
        ) from error

    except ValueError as error:
        raise RuntimeError(
            "El Smithsonian no devolvió una respuesta JSON válida."
        ) from error

    if not isinstance(datos, dict):
        raise RuntimeError(
            "La respuesta del Smithsonian no tiene el formato esperado."
        )

    if "features" not in datos:
        raise RuntimeError(
            "La respuesta no contiene registros de erupciones."
        )

    eventos = datos["features"]

    if not isinstance(eventos, list):
        raise RuntimeError(
            "Los registros recibidos no tienen el formato esperado."
        )

    print(f"Erupciones recibidas: {len(eventos)}")

    return datos


if __name__ == "__main__":

    # Consultar los datos del Smithsonian.
    datos = consultar_erupciones()

    # Guardar la respuesta original.
    guardar_datos_originales(datos)

    # Convertir los registros en un DataFrame.
    dataframe = convertir_a_dataframe(datos)

    # Guardar el histórico procesado.
    guardar_dataframe(dataframe)

    print("\nProceso finalizado correctamente.")
    print(f"Total de erupciones: {len(dataframe)}")
    print(f"Total de columnas: {len(dataframe.columns)}")
