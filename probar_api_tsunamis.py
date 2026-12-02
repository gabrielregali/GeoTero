
"""Prueba de consulta de tsunamis desde 1950."""

import requests


URL_API = (
    "https://www.ngdc.noaa.gov/"
    "hazel/hazard-service/api/v1/tsunamis/events"
)


def probar_api() -> None:
    """Consulta eventos de tsunamis desde 1950."""

    parametros = {
        "minYear": 1950,
        "page": 1
    }

    respuesta = requests.get(
        URL_API,
        params=parametros,
        timeout=60
    )

    respuesta.raise_for_status()

    datos = respuesta.json()

    print("RESULTADO DE LA CONSULTA")
    print("------------------------")
    print(f"Página: {datos['page']}")
    print(f"Registros por página: {datos['itemsPerPage']}")
    print(f"Total de eventos: {datos['totalItems']}")
    print(f"Total de páginas: {datos['totalPages']}")

    print("\nPRIMEROS EVENTOS")

    for evento in datos["items"][:5]:
        print(
            evento["year"],
            evento.get("country"),
            evento.get("locationName")
        )


if __name__ == "__main__":
    probar_api()
