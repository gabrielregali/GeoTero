
"""
Consolidación de la base histórica de terremotos de GeoTero.

Combina los archivos CSV anuales en un único archivo.
Conserva los archivos originales sin modificarlos.
"""

from pathlib import Path

import pandas as pd


CARPETA_DATOS = Path("data/processed")
ARCHIVO_SALIDA = CARPETA_DATOS / "terremotos_completo.csv"

ANIO_INICIO = 1950
ANIO_FIN = 2026


def consolidar_historico() -> None:
    """Combina los archivos anuales y guarda el histórico completo."""

    dataframes = []

    for anio in range(ANIO_INICIO, ANIO_FIN + 1):

        ruta_archivo = CARPETA_DATOS / f"terremotos_{anio}.csv"

        if not ruta_archivo.exists():
            raise FileNotFoundError(
                f"No se encontró el archivo: {ruta_archivo}"
            )

        dataframe_anual = pd.read_csv(ruta_archivo)

        dataframes.append(dataframe_anual)

        print(
            f"Año {anio}: "
            f"{len(dataframe_anual)} registros incorporados."
        )

    dataframe_completo = pd.concat(
        dataframes,
        ignore_index=True
    )

    # Ordenar los registros por fecha.
    dataframe_completo["fecha_hora"] = pd.to_datetime(
        dataframe_completo["fecha_hora"],
        utc=True
    )

    dataframe_completo = dataframe_completo.sort_values(
        by="fecha_hora"
    )

    dataframe_completo = dataframe_completo.reset_index(
        drop=True
    )

    # Guardar el archivo consolidado.
    dataframe_completo.to_csv(
        ARCHIVO_SALIDA,
        index=False,
        encoding="utf-8"
    )

    print("\n" + "=" * 50)
    print("CONSOLIDACIÓN FINALIZADA")
    print("=" * 50)
    print(f"Total de registros: {len(dataframe_completo):,}")
    print(f"Archivo generado: {ARCHIVO_SALIDA}")
    print(
        "Período: "
        f"{dataframe_completo['fecha_hora'].min()} "
        "a "
        f"{dataframe_completo['fecha_hora'].max()}"
    )


def main() -> None:
    """Ejecuta la consolidación histórica."""

    print("GEOTERO - CONSOLIDACIÓN HISTÓRICA DE TERREMOTOS\n")

    consolidar_historico()


if __name__ == "__main__":
    main()
