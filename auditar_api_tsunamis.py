
"""Auditoría del catálogo de tsunamis de NOAA HazEL."""

import requests
import pandas as pd


URL_API = (
    "https://www.ngdc.noaa.gov/"
    "hazel/hazard-service/api/v1/tsunamis/events"
)


def consultar_eventos() -> pd.DataFrame:
    """Descarga todos los eventos de tsunamis desde 1950."""

    registros = []
    pagina = 1
    total_paginas = 1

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

        registros.extend(datos["items"])
        total_paginas = datos["totalPages"]

        print(f"Página {pagina} de {total_paginas} descargada")

        pagina += 1

    return pd.DataFrame(registros)


def auditar_catalogo() -> None:
    """Muestra información general sobre el catálogo."""

    dataframe = consultar_eventos()

    print("\nRESUMEN DEL CATÁLOGO")
    print("--------------------")
    print(f"Cantidad de registros: {len(dataframe)}")
    print(f"Cantidad de columnas: {len(dataframe.columns)}")

    print("\nCOLUMNAS DISPONIBLES")
    print("--------------------")

    for columna in dataframe.columns:
        print(columna)

    print("\nRANGO DE AÑOS")
    print("-------------")
    print(f"Año mínimo: {dataframe['year'].min()}")
    print(f"Año máximo: {dataframe['year'].max()}")

    print("\nDATOS FALTANTES")
    print("---------------")

    faltantes = dataframe.isna().sum()

    for columna, cantidad in faltantes.items():
        if cantidad > 0:
            print(f"{columna}: {cantidad}")

    for columna in ["eventValidity", "causeCode"]:
        if columna in dataframe.columns:
            print(f"\nDISTRIBUCIÓN DE {columna.upper()}")
            print("------------------------------")
            print(dataframe[columna].value_counts(dropna=False))

    print("\nPRIMEROS REGISTROS")
    print("------------------")
    print(dataframe.head().to_string())


    print("\nVERIFICACIONES DE CALIDAD")
    print("-------------------------")

    print(
        "Identificadores duplicados:",
        dataframe["id"].duplicated().sum()
    )

    coordenadas_completas = (
        dataframe["latitude"].notna()
        & dataframe["longitude"].notna()
    )

    coordenadas_validas = (
        dataframe["latitude"].between(-90, 90)
        & dataframe["longitude"].between(-180, 180)
    )

    print(
        "Registros con ambas coordenadas:",
        coordenadas_completas.sum()
    )

    print(
        "Registros con coordenadas válidas:",
        (coordenadas_completas & coordenadas_validas).sum()
    )

    print("\nCAMPOS DE INTERÉS: DATOS FALTANTES")
    print("----------------------------------")

    campos = [
        "maxWaterHeight",
        "eqMagnitude",
        "eqDepth",
        "earthquakeEventId",
        "volcanoEventId",
        "deathsTotal",
        "injuriesTotal",
        "damageMillionsDollarsTotal"
    ]

    for columna in campos:
        faltantes = dataframe[columna].isna().sum()
        porcentaje = faltantes / len(dataframe) * 100

        print(
            f"{columna}: {faltantes} "
            f"({porcentaje:.1f} %)"
        )

    eventos_validos = dataframe[
        dataframe["eventValidity"].isin([3, 4])
    ]

    coordenadas_validas_eventos = eventos_validos[
        eventos_validos["latitude"].between(-90, 90)
        & eventos_validos["longitude"].between(-180, 180)
    ]

    print("\nEVENTOS PROBABLES Y CONFIRMADOS")
    print("--------------------------------")
    print(f"Total: {len(eventos_validos)}")
    print(
        "Con coordenadas válidas:",
        len(coordenadas_validas_eventos)
    )
    print(
        "Sin coordenadas válidas:",
        len(eventos_validos) - len(coordenadas_validas_eventos)
    )

if __name__ == "__main__":
    auditar_catalogo()
