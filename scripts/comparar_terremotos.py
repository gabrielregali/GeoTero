"""Compara terremotos NOAA y USGS y los relaciona con tsunamis."""

import json
import requests
import pandas as pd
import numpy as np


def main() -> None:
    """Ejecuta la comparacion de terremotos y tsunamis."""
    # 1. Cargar terremotos USGS
    usgs = pd.read_csv(
        "data/processed/terremotos_completo.csv"
    )

    usgs["fecha_hora"] = pd.to_datetime(
        usgs["fecha_hora"],
        utc=True,
        errors="coerce"
    )

    usgs["anio"] = pd.to_numeric(
        usgs["anio"],
        errors="coerce"
    )

    usgs["magnitud"] = pd.to_numeric(
        usgs["magnitud"],
        errors="coerce"
    )

    # 2. Descargar catálogo NOAA de terremotos
    url = (
        "https://www.ngdc.noaa.gov/"
        "hazel/hazard-service/api/v1/earthquakes"
    )

    respuesta = requests.get(
        url,
        params={
            "minYear": 1950,
            "maxYear": 2026,
            "itemsPerPage": 200
        },
        timeout=30
    )

    respuesta.raise_for_status()

    datos = respuesta.json()
    registros = datos["items"]

    for pagina in range(2, datos["totalPages"] + 1):

        respuesta = requests.get(
            url,
            params={
                "minYear": 1950,
                "maxYear": 2026,
                "itemsPerPage": 200,
                "page": pagina
            },
            timeout=30
        )

        respuesta.raise_for_status()

        registros.extend(
            respuesta.json()["items"]
        )

    noaa = pd.DataFrame(registros)

    noaa["id"] = pd.to_numeric(
        noaa["id"],
        errors="coerce"
    )

    # 3. Cargar referencias de terremotos desde tsunamis
    with open(
        "data/raw/tsunamis_1950.json",
        encoding="utf-8"
    ) as archivo:
        datos_tsunamis = json.load(archivo)

    tsunamis = pd.DataFrame(
        datos_tsunamis["items"]
    )

    referencias = set(
        pd.to_numeric(
            tsunamis["earthquakeEventId"],
            errors="coerce"
        ).dropna().astype(int)
    )

    noaa_referenciados = noaa.loc[
        noaa["id"].isin(referencias)
    ].copy()

    ids_noaa_encontrados = set(
        noaa_referenciados["id"].dropna().astype(int)
    )

    referencias_sin_catalogo = (
        referencias - ids_noaa_encontrados
    )

    # 4. Construir fecha y hora NOAA
    noaa_referenciados["hora_completa"] = (
        noaa_referenciados[
            ["hour", "minute", "second"]
        ].notna().all(axis=1)
    )

    for columna in [
        "year",
        "month",
        "day",
        "hour",
        "minute",
        "second",
        "latitude",
        "longitude",
        "eqMagnitude"
    ]:
        noaa_referenciados[columna] = pd.to_numeric(
            noaa_referenciados[columna],
            errors="coerce"
        )

    noaa_referenciados["fecha_hora"] = pd.to_datetime(
        {
            "year": noaa_referenciados["year"],
            "month": noaa_referenciados["month"],
            "day": noaa_referenciados["day"],
            "hour": noaa_referenciados["hour"].fillna(0),
            "minute": noaa_referenciados["minute"].fillna(0),
            "second": noaa_referenciados["second"].fillna(0)
        },
        errors="coerce",
        utc=True
    )

    eventos_con_hora = noaa_referenciados.loc[
        noaa_referenciados["hora_completa"]
        & noaa_referenciados["fecha_hora"].notna()
    ]

    print("\nDISPONIBILIDAD DE FECHA Y HORA NOAA")
    print("--------------------------------------")
    print("Referencias NOAA:", len(noaa_referenciados))
    print("Con hora completa:", len(eventos_con_hora))
    print(
        "Sin hora completa:",
        len(noaa_referenciados) - len(eventos_con_hora)
    )

    # 5. Buscar candidatos usando también fecha y hora
    todos_los_candidatos = []

    for _, evento in noaa_referenciados.iterrows():

        # Sin hora completa no hacemos una asignación automática
        if not evento["hora_completa"]:
            continue

        if pd.isna(evento["fecha_hora"]):
            continue

        if pd.isna(evento["latitude"]):
            continue

        if pd.isna(evento["longitude"]):
            continue

        if pd.isna(evento["eqMagnitude"]):
            continue

        # Buscar terremotos USGS dentro de una ventana
        # de una hora antes o después del evento NOAA.
        inicio = (
            evento["fecha_hora"]
            - pd.Timedelta(hours=1)
        )

        fin = (
            evento["fecha_hora"]
            + pd.Timedelta(hours=1)
        )

        candidatos = usgs.loc[
            usgs["fecha_hora"].between(inicio, fin)
        ].dropna(
            subset=[
                "latitud",
                "longitud",
                "magnitud"
            ]
        ).copy()

        if candidatos.empty:
            continue

        # Calcular distancia entre epicentros
        lat1 = np.radians(float(evento["latitude"]))
        lon1 = np.radians(float(evento["longitude"]))

        lat2 = np.radians(
            candidatos["latitud"].to_numpy()
        )

        lon2 = np.radians(
            candidatos["longitud"].to_numpy()
        )

        diferencia_lat = lat2 - lat1
        diferencia_lon = lon2 - lon1

        a = (
            np.sin(diferencia_lat / 2) ** 2
            + np.cos(lat1)
            * np.cos(lat2)
            * np.sin(diferencia_lon / 2) ** 2
        )

        a = np.clip(a, 0, 1)

        candidatos["distancia_km"] = (
            6371 * 2 * np.arcsin(np.sqrt(a))
        )

        candidatos["diferencia_magnitud"] = (
            candidatos["magnitud"]
            - float(evento["eqMagnitude"])
        ).abs()

        candidatos["diferencia_horas"] = (
            candidatos["fecha_hora"]
            - evento["fecha_hora"]
        ).abs().dt.total_seconds() / 3600

        # Aplicar los tres criterios
        cercanos = candidatos.loc[
            (candidatos["distancia_km"] <= 100)
            & (candidatos["diferencia_magnitud"] <= 1)
            & (candidatos["diferencia_horas"] <= 1)
        ].copy()

        for _, candidato in cercanos.iterrows():

            todos_los_candidatos.append({
                "noaa_id": int(evento["id"]),
                "usgs_id": candidato["id"],
                "anio": int(evento["year"]),
                "ubicacion_noaa": evento["locationName"],
                "magnitud_noaa": evento["eqMagnitude"],
                "magnitud_usgs": candidato["magnitud"],
                "distancia_km": candidato["distancia_km"],
                "diferencia_magnitud": candidato[
                    "diferencia_magnitud"
                ],
                "diferencia_horas": candidato[
                    "diferencia_horas"
                ],
                "hora_noaa_completa": True
            })

    # 6. Organizar todos los candidatos
    candidatos_df = pd.DataFrame(
        todos_los_candidatos
    )

    if candidatos_df.empty:
        print("No se encontraron candidatos.")
        raise SystemExit

    # 7. Elegir el candidato más cercano para cada NOAA
    comparaciones = candidatos_df.sort_values(
        ["diferencia_horas", "distancia_km"]
    ).drop_duplicates(
        subset=["noaa_id"],
        keep="first"
    ).copy()

    # Cantidad de candidatos posibles por evento NOAA
    cantidad_candidatos = (
        candidatos_df.groupby("noaa_id")
        .size()
    )

    comparaciones["cantidad_candidatos"] = (
        comparaciones["noaa_id"].map(cantidad_candidatos)
    )

    # 8. Detectar asignaciones repetidas de USGS
    repeticiones_usgs = comparaciones.loc[
        comparaciones["usgs_id"].duplicated(keep=False)
    ].sort_values("usgs_id")

    cantidad_repeticiones = (
        comparaciones["usgs_id"].value_counts()
    )

    comparaciones["usgs_repetido"] = (
        comparaciones["usgs_id"].map(cantidad_repeticiones) > 1
    )

    # 9. Identificar eventos sin candidato
    ids_con_candidato = set(
        comparaciones["noaa_id"]
    )

    ids_sin_candidato = (
        ids_noaa_encontrados - ids_con_candidato
    )

    # 10. Generar catálogo enriquecido de relaciones
    # entre tsunamis NOAA y terremotos USGS

    # Cargar el catálogo completo de tsunamis NOAA
    tsunamis_app = pd.read_csv(
        "data/processed/tsunamis_completo_1950.csv"
    )

    # Preparar las referencias entre tsunamis y terremotos NOAA
    tsunamis_app["earthquakeEventId"] = pd.to_numeric(
        tsunamis_app["earthquakeEventId"],
        errors="coerce"
    )

    tsunamis_app["id"] = pd.to_numeric(
        tsunamis_app["id"],
        errors="coerce"
    )

    referencias_tsunamis = tsunamis_app.dropna(
        subset=["id", "earthquakeEventId"]
    ).copy()

    referencias_tsunamis["id"] = (
        referencias_tsunamis["id"].astype(int)
    )

    referencias_tsunamis["earthquakeEventId"] = (
        referencias_tsunamis["earthquakeEventId"].astype(int)
    )

    # Seleccionar y renombrar los datos del tsunami
    datos_tsunamis = referencias_tsunamis[
        [
            "id",
            "year",
            "month",
            "day",
            "eventValidity",
            "causeCode",
            "eqMagnitude",
            "eqDepth",
            "country",
            "locationName",
            "latitude",
            "longitude",
            "maxWaterHeight",
            "deathsTotal",
            "injuriesTotal",
            "damageMillionsDollarsTotal",
            "earthquakeEventId"
        ]
    ].rename(
        columns={
            "id": "tsunami_id",
            "year": "tsunami_anio",
            "month": "tsunami_mes",
            "day": "tsunami_dia",
            "eventValidity": "tsunami_validez",
            "causeCode": "tsunami_causa",
            "eqMagnitude": "tsunami_magnitud_referenciada",
            "eqDepth": "tsunami_profundidad_referenciada",
            "country": "tsunami_pais",
            "locationName": "tsunami_ubicacion",
            "latitude": "tsunami_latitud",
            "longitude": "tsunami_longitud",
            "maxWaterHeight": "tsunami_altura_maxima",
            "deathsTotal": "tsunami_muertes",
            "injuriesTotal": "tsunami_heridos",
            "damageMillionsDollarsTotal": "tsunami_danos_millones_usd",
            "earthquakeEventId": "noaa_id"
        }
    )

    # Identificar las referencias con correspondencia USGS
    ids_tsunamis = set(
        datos_tsunamis["noaa_id"]
    )

    ids_con_correspondencia = set(
        comparaciones["noaa_id"]
    )

    print("\nCONTROL DE REFERENCIAS")
    print("--------------------------")
    print(
        "Referencias con correspondencia USGS:",
        len(ids_con_correspondencia)
    )
    print(
        "Presentes en el catálogo completo NOAA:",
        len(ids_con_correspondencia & ids_tsunamis)
    )
    print(
        "Ausentes del catálogo completo NOAA:",
        len(ids_con_correspondencia - ids_tsunamis)
    )

    # Relacionar los datos completos del tsunami
    # con la correspondencia NOAA-USGS
    relaciones = datos_tsunamis.merge(
        comparaciones,
        on="noaa_id",
        how="inner"
    )

    # Incorporar las coordenadas y características del terremoto USGS
    datos_usgs = usgs[
        [
            "id",
            "latitud",
            "longitud",
            "ubicacion",
            "profundidad_km",
            "tipo_magnitud"
        ]
    ].rename(
        columns={
            "id": "usgs_id",
            "latitud": "terremoto_latitud",
            "longitud": "terremoto_longitud",
            "ubicacion": "terremoto_ubicacion",
            "profundidad_km": "terremoto_profundidad_km",
            "tipo_magnitud": "terremoto_tipo_magnitud"
        }
    )

    relaciones = relaciones.merge(
        datos_usgs,
        on="usgs_id",
        how="left"
    )

    # Incorporar fecha y hora del terremoto USGS
    fechas_usgs = usgs[
        ["id", "fecha_hora"]
    ].rename(
        columns={
            "id": "usgs_id",
            "fecha_hora": "fecha_hora_usgs"
        }
    )

    relaciones = relaciones.merge(
        fechas_usgs,
        on="usgs_id",
        how="left"
    )

    # Guardar el catálogo enriquecido
    relaciones.to_csv(
        "data/processed/relaciones_terremotos_tsunamis.csv",
        index=False,
        encoding="utf-8"
    )

    print("\nCATÁLOGO DE RELACIONES ENRIQUECIDO")
    print("----------------------------------")
    print("Relaciones generadas:", len(relaciones))
    print("Terremotos USGS diferentes:", relaciones["usgs_id"].nunique())
    print("Tsunamis relacionados:", relaciones["tsunami_id"].nunique())
    print("Columnas generadas:", len(relaciones.columns))

    print("\nCOORDENADAS")
    print("----------------------------------")
    print(
        "Tsunamis sin coordenadas:",
        relaciones[
            ["tsunami_latitud", "tsunami_longitud"]
        ].isna().any(axis=1).sum()
    )
    print(
        "Terremotos sin coordenadas:",
        relaciones[
            ["terremoto_latitud", "terremoto_longitud"]
        ].isna().any(axis=1).sum()
    )

    # 11. Mostrar resumen
    print("\nRESUMEN GENERAL")
    print("--------------------------")
    print("Referencias de tsunamis:", len(referencias))
    print("Terremotos encontrados en NOAA:", len(noaa_referenciados))
    print("Referencias sin registro NOAA:", len(referencias_sin_catalogo))
    print("Eventos NOAA comparados:", len(noaa_referenciados))
    print("Eventos con candidato USGS:", len(comparaciones))
    print("Eventos sin candidato USGS:", len(ids_sin_candidato))

    print("\nCANTIDAD DE CANDIDATOS POR EVENTO")
    print("--------------------------")
    print(
        "Con un solo candidato:",
        (comparaciones["cantidad_candidatos"] == 1).sum()
    )
    print(
        "Con varios candidatos:",
        (comparaciones["cantidad_candidatos"] > 1).sum()
    )

    print("\nASIGNACIONES REPETIDAS")
    print("--------------------------")
    print(
        "Eventos NOAA asociados a un USGS ya utilizado:",
        len(repeticiones_usgs)
    )
    print(
        "Identificadores USGS repetidos:",
        repeticiones_usgs["usgs_id"].nunique()
    )

    print("\nCALIDAD DE LAS CORRESPONDENCIAS")
    print("--------------------------")
    print(
        "Distancia hasta 10 km:",
        (comparaciones["distancia_km"] <= 10).sum()
    )
    print(
        "Distancia hasta 25 km:",
        (comparaciones["distancia_km"] <= 25).sum()
    )
    print(
        "Distancia hasta 50 km:",
        (comparaciones["distancia_km"] <= 50).sum()
    )
    print(
        "Diferencia horaria hasta 1 hora:",
        (comparaciones["diferencia_horas"] <= 1).sum()
    )

    print("\nEVENTOS SIN CANDIDATO USGS")
    print("--------------------------")
    print(
        sorted(ids_sin_candidato)[:30]
    )

    print("\nEVENTOS CON VARIOS CANDIDATOS")
    print("--------------------------")
    ambiguos = comparaciones.loc[
        comparaciones["cantidad_candidatos"] > 1
    ].sort_values(
        "cantidad_candidatos",
        ascending=False
    )

    if ambiguos.empty:
        print("No se encontraron casos ambiguos.")
    else:
        print(
            ambiguos[
                [
                    "noaa_id",
                    "usgs_id",
                    "anio",
                    "cantidad_candidatos",
                    "distancia_km",
                    "diferencia_magnitud"
                ]
            ].head(20).to_string(index=False)
        )

    print("\nASIGNACIONES USGS REPETIDAS")
    print("--------------------------")
    if repeticiones_usgs.empty:
        print("No se encontraron asignaciones repetidas.")
    else:
        print(
            repeticiones_usgs[
                [
                    "noaa_id",
                    "usgs_id",
                    "anio",
                    "distancia_km",
                    "diferencia_magnitud"
                ]
            ].to_string(index=False)
        )

    # 12. Investigar las asignaciones USGS repetidas

    print("\nDETALLE DE LAS ASIGNACIONES REPETIDAS")
    print("--------------------------------------")

    ids_usgs_repetidos = (
        repeticiones_usgs["usgs_id"].unique()
    )

    ids_noaa_repetidos = comparaciones.loc[
        comparaciones["usgs_id"].isin(ids_usgs_repetidos),
        "noaa_id"
    ].unique()

    # Incorporar fecha y hora de NOAA
    detalle_noaa = noaa_referenciados[
        [
            "id",
            "year",
            "month",
            "day",
            "hour",
            "minute",
            "second",
            "locationName"
        ]
    ].copy()

    detalle_noaa = detalle_noaa.rename(
        columns={
            "id": "noaa_id",
            "locationName": "ubicacion_noaa"
        }
    )

    # Incorporar fecha y hora de USGS
    detalle_usgs = usgs[
        [
            "id",
            "fecha_hora",
            "ubicacion"
        ]
    ].copy()

    detalle_usgs = detalle_usgs.rename(
        columns={
            "id": "usgs_id",
            "fecha_hora": "fecha_hora_usgs",
            "ubicacion": "ubicacion_usgs"
        }
    )

    # Recuperar todos los candidatos de esos eventos NOAA
    detalle = candidatos_df.loc[
        candidatos_df["noaa_id"].isin(ids_noaa_repetidos)
    ].copy()

    detalle = detalle.merge(
        detalle_noaa,
        on="noaa_id",
        how="left"
    )

    detalle = detalle.merge(
        detalle_usgs,
        on="usgs_id",
        how="left"
    )

    # Mostrar los cinco candidatos más cercanos temporalmente
    # para cada evento NOAA
    for noaa_id in ids_noaa_repetidos:

        grupo = detalle.loc[
            detalle["noaa_id"] == noaa_id
        ].copy()

        grupo = grupo.sort_values(
            ["diferencia_horas", "distancia_km"],
            na_position="last"
        )

        print("\nEvento NOAA:", noaa_id)

        print(
            grupo[
                [
                    "usgs_id",
                    "year",
                    "month",
                    "day",
                    "hour",
                    "minute",
                    "second",
                    "fecha_hora_usgs",
                    "distancia_km",
                    "diferencia_magnitud",
                    "diferencia_horas",
                    "ubicacion_usgs"
                ]
            ].head(5).to_string(index=False)
        )


if __name__ == "__main__":
    main()
