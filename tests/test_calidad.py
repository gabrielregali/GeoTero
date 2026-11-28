
"""Pruebas automatizadas para el análisis de calidad."""

import unittest

import pandas as pd

from geotero.analisis_calidad import analizar_calidad


class TestAnalizarCalidad(unittest.TestCase):
    """Prueba los controles de calidad de los registros sísmicos."""

    def setUp(self) -> None:
        """Prepara registros de ejemplo para las pruebas."""

        self.dataframe = pd.DataFrame({
            "id": ["evento_1", "evento_2", "evento_3"],
            "fecha_hora": pd.to_datetime([
                "2020-01-01",
                "2021-01-01",
                "2022-01-01"
            ], utc=True),
            "magnitud": [5.5, 6.2, 7.1],
            "profundidad_km": [10.0, 50.0, 100.0],
            "latitud": [-34.0, 20.0, 45.0],
            "longitud": [-58.0, 30.0, 100.0],
            "ubicacion": [
                "Argentina",
                "Japón",
                "Chile"
            ]
        })

    def test_registros_correctos(self) -> None:
        """Comprueba que los registros correctos no tengan observaciones."""

        resultado = analizar_calidad(self.dataframe)

        self.assertFalse(resultado.any().any())

    def test_identificador_faltante(self) -> None:
        """Detecta identificadores faltantes."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "id"] = None

        resultado = analizar_calidad(dataframe)

        self.assertTrue(
            resultado.loc[0, "Identificadores faltantes"]
        )

    def test_identificadores_duplicados(self) -> None:
        """Detecta todos los registros con identificadores duplicados."""

        dataframe = self.dataframe.copy()
        dataframe.loc[1, "id"] = "evento_1"

        resultado = analizar_calidad(dataframe)

        self.assertTrue(
            resultado.loc[0, "Identificadores duplicados"]
        )

        self.assertTrue(
            resultado.loc[1, "Identificadores duplicados"]
        )

    def test_profundidad_faltante(self) -> None:
        """Detecta profundidades faltantes."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "profundidad_km"] = None

        resultado = analizar_calidad(dataframe)

        self.assertTrue(
            resultado.loc[0, "Profundidades faltantes"]
        )

    def test_profundidad_negativa(self) -> None:
        """Detecta profundidades negativas."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "profundidad_km"] = -5.0

        resultado = analizar_calidad(dataframe)

        self.assertTrue(
            resultado.loc[0, "Profundidades negativas"]
        )

    def test_latitud_fuera_de_rango(self) -> None:
        """Detecta latitudes fuera del rango permitido."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "latitud"] = 95.0

        resultado = analizar_calidad(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Latitudes faltantes o fuera de rango"
            ]
        )

    def test_longitud_fuera_de_rango(self) -> None:
        """Detecta longitudes fuera del rango permitido."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "longitud"] = 200.0

        resultado = analizar_calidad(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Longitudes faltantes o fuera de rango"
            ]
        )

    def test_ubicacion_faltante(self) -> None:
        """Detecta ubicaciones faltantes."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "ubicacion"] = None

        resultado = analizar_calidad(dataframe)

        self.assertTrue(
            resultado.loc[0, "Ubicaciones faltantes"]
        )


    def test_fecha_faltante(self) -> None:
        """Detecta fechas faltantes."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "fecha_hora"] = pd.NaT

        resultado = analizar_calidad(dataframe)

        self.assertTrue(
            resultado.loc[0, "Fechas faltantes"]
        )

    def test_magnitud_faltante(self) -> None:
        """Detecta magnitudes faltantes."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "magnitud"] = None

        resultado = analizar_calidad(dataframe)

        self.assertTrue(
            resultado.loc[0, "Magnitudes faltantes"]
        )

    def test_coordenadas_faltantes(self) -> None:
        """Detecta coordenadas geográficas faltantes."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "latitud"] = None
        dataframe.loc[1, "longitud"] = None

        resultado = analizar_calidad(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Latitudes faltantes o fuera de rango"
            ]
        )

        self.assertTrue(
            resultado.loc[
                1,
                "Longitudes faltantes o fuera de rango"
            ]
        )

    def test_multiples_observaciones(self) -> None:
        """Detecta varios problemas en un mismo registro."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "id"] = None
        dataframe.loc[0, "profundidad_km"] = -5.0
        dataframe.loc[0, "ubicacion"] = None

        resultado = analizar_calidad(dataframe)

        cantidad_observaciones = int(
            resultado.loc[0].sum()
        )

        self.assertEqual(cantidad_observaciones, 3)


if __name__ == "__main__":
    unittest.main()

