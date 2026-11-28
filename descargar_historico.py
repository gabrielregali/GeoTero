
"""
Descarga histórica de terremotos para GeoTero.
"""

from geotero.terremotos import descargar_historico


def main() -> None:
    """Ejecuta la descarga histórica desde 1950."""
    print("=" * 50)
    print("GEOTERO - DESCARGA HISTÓRICA DE TERREMOTOS")
    print("=" * 50)

    descargar_historico(
        anio_inicio=1950,
        anio_fin=2026
    )

    print("\nProceso terminado.")


if __name__ == "__main__":
    main()
