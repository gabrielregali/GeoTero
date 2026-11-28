
"""
Verificación de integridad de la base histórica de GeoTero.

Revisa los archivos CSV anuales descargados desde USGS.
No modifica los archivos originales.
"""

from pathlib import Path

import pandas as pd


# Directorios del proyecto.
CARPETA_DATOS = Path("data/processed")

# Período histórico esperado.
ANIO_INICIO = 1950
ANIO_FIN = 2026


def cargar_archivos_historicos() -> tuple[pd.DataFrame, list[int]]:
    """Carga los CSV anuales y devuelve los datos consolidados."""

    dataframes = []
    anios_faltantes = []

    for anio in range(ANIO_INICIO, ANIO_FIN + 1):

        ruta_archivo = CARPETA_DATOS / f"terremotos_{anio}.csv"

        if ruta_archivo.exists():
            dataframe_anual = pd.read_csv(ruta_archivo)

            # Guardamos el año del archivo para poder verificarlo.
            dataframe_anual["anio_archivo"] = anio

            dataframes.append(dataframe_anual)

        else:
            anios_faltantes.append(anio)

    if len(dataframes) == 0:
        return pd.DataFrame(), anios_faltantes

    dataframe_completo = pd.concat(
        dataframes,
        ignore_index=True
    )

    return dataframe_completo, anios_faltantes


def verificar_base(dataframe: pd.DataFrame,
                   anios_faltantes: list[int]) -> None:
    """Realiza los controles básicos de integridad."""

    print("\n" + "=" * 55)
    print("GEOTERO - CONTROL DE CALIDAD DE DATOS")
    print("=" * 55)

    # 1. Cantidad de archivos.
    cantidad_esperada = ANIO_FIN - ANIO_INICIO + 1
    cantidad_encontrada = cantidad_esperada - len(anios_faltantes)

    print("\n1. ARCHIVOS HISTÓRICOS")
    print(f"Años esperados: {cantidad_esperada}")
    print(f"Archivos encontrados: {cantidad_encontrada}")
    print(f"Archivos faltantes: {len(anios_faltantes)}")

    if len(anios_faltantes) > 0:
        print(f"Años faltantes: {anios_faltantes}")

    # Si no hay datos, no podemos continuar con los controles.
    if dataframe.empty:
        print("\nNo hay datos disponibles para analizar.")
        return

    # 2. Cantidad total de registros.
    print("\n2. CANTIDAD DE TERREMOTOS")
    print(f"Total de registros: {len(dataframe):,}")

    # 3. Identificadores duplicados.
    print("\n3. IDENTIFICADORES")

    if "id" in dataframe.columns:
        duplicados = dataframe["id"].duplicated().sum()
        print(f"Identificadores duplicados: {duplicados}")
    else:
        print("No se encontró la columna id.")

    # 4. Control de fechas.
    print("\n4. CONTROL DE FECHAS")

    if "fecha_hora" in dataframe.columns:
        fechas = pd.to_datetime(
            dataframe["fecha_hora"],
            errors="coerce",
            utc=True
        )

        fechas_invalidas = fechas.isna().sum()

        print(f"Fechas inválidas o faltantes: {fechas_invalidas}")

        fechas_validas = fechas.dropna()

        if not fechas_validas.empty:
            print(f"Fecha más antigua: {fechas_validas.min()}")
            print(f"Fecha más reciente: {fechas_validas.max()}")

            anios_fecha = fechas.dt.year

            fechas_fuera_de_anio = (
                anios_fecha.notna()
                & (anios_fecha != dataframe["anio_archivo"])
            )

            cantidad_fuera_de_anio = fechas_fuera_de_anio.sum()

            print(
                "Registros cuya fecha no coincide con "
                f"el archivo anual: {cantidad_fuera_de_anio}"
            )

    else:
        print("No se encontró la columna fecha_hora.")

    # 5. Control de magnitudes.
    print("\n5. CONTROL DE MAGNITUDES")

    if "magnitud" in dataframe.columns:
        magnitudes = pd.to_numeric(
            dataframe["magnitud"],
            errors="coerce"
        )

        print(f"Magnitudes faltantes: {magnitudes.isna().sum()}")

        magnitudes_validas = magnitudes.dropna()

        if not magnitudes_validas.empty:
            print(f"Magnitud mínima: {magnitudes_validas.min()}")
            print(f"Magnitud máxima: {magnitudes_validas.max()}")

    else:
        print("No se encontró la columna magnitud.")

    print("\n" + "=" * 55)
    print("CONTROL FINALIZADO")
    print("=" * 55)


def main() -> None:
    """Ejecuta la verificación de la base histórica."""

    print("Leyendo archivos históricos de GeoTero...")

    dataframe, anios_faltantes = cargar_archivos_historicos()

    verificar_base(dataframe, anios_faltantes)


if __name__ == "__main__":
    main()
