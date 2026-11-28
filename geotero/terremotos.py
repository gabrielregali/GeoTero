
"""Funciones para consultar información sísmica del USGS."""

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import pandas as pd
import requests


URL_USGS = "https://earthquake.usgs.gov/fdsnws/event/1/query"

# Directorio principal del proyecto GeoTero.
RUTA_PROYECTO = Path(__file__).resolve().parent.parent

COLUMNAS_TERREMOTOS = [
    "id",
    "fecha_hora",
    "anio",
    "magnitud",
    "tipo_magnitud",
    "profundidad_km",
    "latitud",
    "longitud",
    "ubicacion",
    "tsunami",
    "significancia",
    "alerta",
    "intensidad_mmi",
    "personas_que_sintieron",
    "cantidad_estaciones",
    "distancia_minima",
    "gap",
    "rms",
    "estado",
    "red"
]


def consultar_terremotos(
    fecha_inicio: str,
    fecha_fin: str,
    magnitud_minima: float = 5.0
) -> dict[str, Any]:
    """
    Consulta los terremotos registrados por USGS en un período.

    Recupera todos los resultados mediante paginación.

    Args:
        fecha_inicio: Fecha inicial en formato YYYY-MM-DD.
        fecha_fin: Fecha final en formato YYYY-MM-DD.
        magnitud_minima: Magnitud mínima de los eventos.

    Returns:
        Diccionario con los eventos GeoJSON recibidos de USGS.

    Raises:
        RuntimeError: Si falla la consulta o la respuesta del servicio.
        ValueError: Si la respuesta no tiene la estructura esperada.
    """

    limite = 20000
    offset = 1
    eventos_totales = []

    while True:
        parametros = {
            "format": "geojson",
            "starttime": fecha_inicio,
            "endtime": fecha_fin,
            "minmagnitude": magnitud_minima,
            "orderby": "time-asc",
            "limit": limite,
            "offset": offset
        }

        try:
            respuesta = requests.get(
                URL_USGS,
                params=parametros,
                timeout=60
            )

            respuesta.raise_for_status()

        except requests.exceptions.Timeout as error:
            raise RuntimeError(
                "Se agotó el tiempo de espera al consultar USGS."
            ) from error

        except requests.exceptions.ConnectionError as error:
            raise RuntimeError(
                "No se pudo establecer conexión con USGS."
            ) from error

        except requests.exceptions.HTTPError as error:
            raise RuntimeError(
                f"USGS respondió con un error HTTP: {error}"
            ) from error

        except requests.exceptions.RequestException as error:
            raise RuntimeError(
                f"Error durante la consulta al USGS: {error}"
            ) from error

        try:
            datos_pagina = respuesta.json()

        except requests.exceptions.JSONDecodeError as error:
            raise RuntimeError(
                "USGS devolvió una respuesta que no contiene JSON válido."
            ) from error

        if not isinstance(datos_pagina, dict):
            raise ValueError(
                "La respuesta de USGS no tiene el formato esperado."
            )

        eventos_pagina = datos_pagina.get("features")

        if not isinstance(eventos_pagina, list):
            raise ValueError(
                "La respuesta de USGS no contiene una lista de eventos."
            )

        cantidad_recibida = len(eventos_pagina)

        eventos_totales.extend(eventos_pagina)

        print(
            f"Página recibida. Eventos acumulados: "
            f"{len(eventos_totales)}"
        )

        if cantidad_recibida < limite:
            break

        offset += cantidad_recibida

    return {"features": eventos_totales}



def convertir_a_dataframe(
    datos: dict[str, Any]
) -> pd.DataFrame:
    """
    Convierte los eventos GeoJSON de USGS en un DataFrame.

    Selecciona 20 campos relevantes para el análisis sísmico
    de GeoTero.

    Args:
        datos: Respuesta GeoJSON obtenida desde USGS.

    Returns:
        DataFrame con los datos seleccionados de cada terremoto.

    Raises:
        ValueError: Si los datos recibidos tienen un formato incorrecto.
    """

    if not isinstance(datos, dict):
        raise ValueError(
            "Los datos recibidos no tienen el formato esperado."
        )

    eventos = datos.get("features")

    if not isinstance(eventos, list):
        raise ValueError(
            "Los datos recibidos no contienen una lista de eventos."
        )

    registros = []

    for evento in eventos:

        if not isinstance(evento, dict):
            raise ValueError(
                "Un evento contiene un formato incorrecto."
            )

        propiedades = evento.get("properties", {})
        geometria = evento.get("geometry") or {}

        if not isinstance(propiedades, dict):
            raise ValueError(
                "Un evento contiene propiedades con formato incorrecto."
            )

        if not isinstance(geometria, dict):
            raise ValueError(
                "Un evento contiene una geometría con formato incorrecto."
            )

        coordenadas = geometria.get("coordinates")

        # Convertir el timestamp Unix a fecha y hora UTC.
        timestamp = propiedades.get("time")

        if timestamp is not None:

            if (
                not isinstance(timestamp, (int, float))
                or isinstance(timestamp, bool)
            ):
                raise ValueError(
                    "Un evento contiene una fecha con formato incorrecto."
                )

            fecha_referencia = datetime(
                1970,
                1,
                1,
                tzinfo=timezone.utc
            )

            try:
                fecha_hora = fecha_referencia + timedelta(
                    milliseconds=timestamp
                )
            except (OverflowError, TypeError, ValueError) as error:
                raise ValueError(
                    "No se pudo convertir la fecha de un evento."
                ) from error

            anio = fecha_hora.year

        else:
            fecha_hora = None
            anio = None

        # Extraer longitud, latitud y profundidad.
        if (
            isinstance(coordenadas, (list, tuple))
            and len(coordenadas) >= 3
        ):
            longitud = coordenadas[0]
            latitud = coordenadas[1]
            profundidad = coordenadas[2]

            valores_coordenadas = [
                longitud,
                latitud,
                profundidad
            ]

            for valor in valores_coordenadas:
                if (
                    valor is not None
                    and (
                        not isinstance(valor, (int, float))
                        or isinstance(valor, bool)
                    )
                ):
                    raise ValueError(
                        "Un evento contiene coordenadas no numéricas."
                    )

        else:
            longitud = None
            latitud = None
            profundidad = None

        # Construir el registro con los 20 campos seleccionados.
        registro = {
            "id": evento.get("id"),
            "fecha_hora": fecha_hora,
            "anio": anio,
            "magnitud": propiedades.get("mag"),
            "tipo_magnitud": propiedades.get("magType"),
            "profundidad_km": profundidad,
            "latitud": latitud,
            "longitud": longitud,
            "ubicacion": propiedades.get("place"),
            "tsunami": propiedades.get("tsunami"),
            "significancia": propiedades.get("sig"),
            "alerta": propiedades.get("alert"),
            "intensidad_mmi": propiedades.get("mmi"),
            "personas_que_sintieron": propiedades.get("felt"),
            "cantidad_estaciones": propiedades.get("nst"),
            "distancia_minima": propiedades.get("dmin"),
            "gap": propiedades.get("gap"),
            "rms": propiedades.get("rms"),
            "estado": propiedades.get("status"),
            "red": propiedades.get("net")
        }

        registros.append(registro)

    dataframe = pd.DataFrame(
        registros,
        columns=COLUMNAS_TERREMOTOS
    )

    return dataframe



def guardar_datos_originales(
    datos: dict[str, Any],
    ruta_archivo: Path
) -> None:
    """
    Guarda los datos originales recibidos desde USGS en formato JSON.

    Args:
        datos: Respuesta con los eventos sísmicos.
        ruta_archivo: Ubicación y nombre del archivo JSON.

    Raises:
        ValueError: Si los datos no tienen formato de diccionario.
        RuntimeError: Si no se pueden guardar los datos.
    """

    if not isinstance(datos, dict):
        raise ValueError(
            "Los datos originales deben tener formato de diccionario."
        )

    try:
        ruta_archivo.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            ruta_archivo,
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
            f"No se pudieron guardar los datos originales "
            f"en {ruta_archivo}: {error}"
        ) from error



def guardar_dataframe(
    dataframe: pd.DataFrame,
    ruta_archivo: Path
) -> None:
    """
    Guarda el DataFrame procesado en formato CSV.

    Args:
        dataframe: Datos sísmicos procesados.
        ruta_archivo: Ubicación y nombre del archivo CSV.

    Raises:
        TypeError: Si los datos no son un DataFrame.
        RuntimeError: Si no se puede guardar el archivo.
    """

    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError(
            "Los datos que se desean guardar deben ser un DataFrame."
        )

    try:
        ruta_archivo.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        dataframe.to_csv(
            ruta_archivo,
            index=False,
            encoding="utf-8"
        )

    except (OSError, ValueError) as error:
        raise RuntimeError(
            f"No se pudo guardar el archivo CSV "
            f"en {ruta_archivo}: {error}"
        ) from error


def cargar_datos_originales(
    ruta_archivo: Path
) -> dict[str, Any]:
    """
    Lee los datos originales guardados en un archivo JSON.

    Args:
        ruta_archivo: Ubicación del archivo JSON.

    Returns:
        Diccionario con los eventos sísmicos originales.

    Raises:
        FileNotFoundError: Si el archivo no existe.
        ValueError: Si el archivo contiene JSON inválido.
        OSError: Si ocurre un problema al leerlo.
    """

    try:
        with open(
            ruta_archivo,
            "r",
            encoding="utf-8"
        ) as archivo:
            datos = json.load(archivo)

    except FileNotFoundError as error:
        raise FileNotFoundError(
            f"No se encontró el archivo: {ruta_archivo}"
        ) from error

    except json.JSONDecodeError as error:
        raise ValueError(
            f"El archivo JSON está dañado o tiene formato inválido: "
            f"{ruta_archivo}"
        ) from error

    except OSError as error:
        raise OSError(
            f"No se pudo leer el archivo {ruta_archivo}: {error}"
        ) from error

    if not isinstance(datos, dict):
        raise ValueError(
            f"El archivo no contiene un objeto JSON válido: "
            f"{ruta_archivo}"
        )

    return datos


def procesar_anio(anio: int) -> None:
    """
    Descarga y guarda los terremotos de un año.

    Si los archivos ya existen, evita repetir la descarga.
    Si existe el JSON pero falta el CSV, reconstruye el CSV.

    Args:
        anio: Año que se desea procesar.

    Raises:
        ValueError: Si el año no es válido.
        RuntimeError: Si no se puede completar el procesamiento.
    """

    ahora = datetime.now(timezone.utc)

    if not isinstance(anio, int) or isinstance(anio, bool):
        raise ValueError("El año debe ser un número entero.")

    if anio < 1950 or anio > ahora.year:
        raise ValueError(
            f"El año debe estar entre 1950 y {ahora.year}."
        )

    carpeta_raw = RUTA_PROYECTO / "data" / "raw"
    carpeta_processed = RUTA_PROYECTO / "data" / "processed"

    archivo_json = carpeta_raw / f"terremotos_{anio}.json"
    archivo_csv = carpeta_processed / f"terremotos_{anio}.csv"

    try:
        # Si ambos archivos existen, el año ya está procesado.
        if archivo_json.exists() and archivo_csv.exists():
            print(f"Año {anio}: ya procesado. Se omite.")
            return

        # Si existe el JSON, recuperamos los datos originales.
        if archivo_json.exists():
            print(f"Año {anio}: recuperando datos originales.")
            datos = cargar_datos_originales(archivo_json)

        else:
            print(f"Año {anio}: consultando USGS.")

            fecha_inicio = f"{anio}-01-01"

            if anio == ahora.year:
                fecha_fin = ahora.strftime("%Y-%m-%dT%H:%M:%S")
            else:
                fecha_fin = f"{anio}-12-31T23:59:59"

            datos = consultar_terremotos(
                fecha_inicio=fecha_inicio,
                fecha_fin=fecha_fin,
                magnitud_minima=5.0
            )

            guardar_datos_originales(datos, archivo_json)

        # Convertir y guardar los datos procesados.
        dataframe = convertir_a_dataframe(datos)
        guardar_dataframe(dataframe, archivo_csv)

        print(
            f"Año {anio}: {len(dataframe)} terremotos guardados."
        )

    except (RuntimeError, OSError, ValueError, TypeError) as error:
        raise RuntimeError(
            f"No se pudo procesar el año {anio}: {error}"
        ) from error


def descargar_historico(
    anio_inicio: int = 1950,
    anio_fin: int | None = None
) -> None:
    """
    Descarga y procesa los terremotos año por año.

    Args:
        anio_inicio: Primer año de la descarga.
        anio_fin: Último año. Si no se indica, utiliza el año actual.

    Raises:
        ValueError: Si los años indicados no son válidos.
        RuntimeError: Si falla el procesamiento de algún año.
    """

    anio_actual = datetime.now(timezone.utc).year

    if anio_fin is None:
        anio_fin = anio_actual

    if (
        not isinstance(anio_inicio, int)
        or isinstance(anio_inicio, bool)
    ):
        raise ValueError("El año inicial debe ser un número entero.")

    if (
        not isinstance(anio_fin, int)
        or isinstance(anio_fin, bool)
    ):
        raise ValueError("El año final debe ser un número entero.")

    if anio_inicio < 1950 or anio_inicio > anio_actual:
        raise ValueError(
            f"El año inicial debe estar entre 1950 y {anio_actual}."
        )

    if anio_fin < 1950 or anio_fin > anio_actual:
        raise ValueError(
            f"El año final debe estar entre 1950 y {anio_actual}."
        )

    if anio_inicio > anio_fin:
        raise ValueError(
            "El año inicial no puede ser posterior al año final."
        )

    for anio in range(anio_inicio, anio_fin + 1):
        procesar_anio(anio)

    print("\nDescarga histórica finalizada.")
