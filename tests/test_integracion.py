
"""Pruebas para el análisis de calidad de la integración."""

import unittest

import pandas as pd

from geotero.analisis_calidad_integracion import (
    analizar_calidad_integracion
)


class TestAnalizarCalidadIntegracion(unittest.TestCase):
    """Comprueba los controles de calidad de las relaciones."""

    def setUp(self):
        """Prepara relaciones de ejemplo para las pruebas."""

        self.dataframe = pd.DataFrame({
            "tsunami_id": [100, 200, 300],
            "noaa_id": [1000, 2000, 3000],
            "usgs_id": ["usgs_1", "usgs_2", "usgs_3"],
            "tsunami_anio": [2000, 2010, 2020],
            "magnitud_usgs": [6.5, 7.0, 8.0],
            "distancia_km": [5.0, 10.0, 20.0],
            "diferencia_horas": [0.2, -0.5, 1.0],
            "diferencia_magnitud": [0.2, -0.5, 1.0],
            "cantidad_candidatos": [1, 1, 1],
            "tsunami_latitud": [-30.0, 10.0, 45.0],
            "tsunami_longitud": [-70.0, 20.0, 100.0],
            "terremoto_latitud": [-30.1, 10.1, 45.1],
            "terremoto_longitud": [-70.1, 20.1, 100.1]
        })

    def test_registros_correctos(self):
        """Comprueba que las relaciones válidas no tengan observaciones."""

        resultado = analizar_calidad_integracion(
            self.dataframe
        )

        self.assertFalse(resultado.any().any())

    def test_identificadores_faltantes(self):
        """Detecta identificadores faltantes."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "tsunami_id"] = None
        dataframe.loc[1, "noaa_id"] = None
        dataframe.loc[2, "usgs_id"] = None

        resultado = analizar_calidad_integracion(dataframe)

        self.assertTrue(
            resultado.loc[0, "Identificadores de tsunami faltantes"]
        )

        self.assertTrue(
            resultado.loc[1, "Identificadores NOAA faltantes"]
        )

        self.assertTrue(
            resultado.loc[2, "Identificadores USGS faltantes"]
        )

    def test_identificadores_duplicados(self):
        """Detecta identificadores repetidos."""

        dataframe = self.dataframe.copy()
        dataframe.loc[1, "usgs_id"] = "usgs_1"

        resultado = analizar_calidad_integracion(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Identificadores USGS asignados más de una vez"
            ]
        )

        self.assertTrue(
            resultado.loc[
                1,
                "Identificadores USGS asignados más de una vez"
            ]
        )

    def test_candidatos_multiples(self):
        """Detecta relaciones que requieren revisión."""

        dataframe = self.dataframe.copy()
        dataframe.loc[1, "cantidad_candidatos"] = 3

        resultado = analizar_calidad_integracion(dataframe)

        self.assertTrue(
            resultado.loc[
                1,
                "Candidatos múltiples (requieren revisión)"
            ]
        )

        self.assertFalse(
            resultado.loc[
                0,
                "Candidatos múltiples (requieren revisión)"
            ]
        )

    def test_diferencias_temporales(self):
        """Detecta diferencias mayores a una hora."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "diferencia_horas"] = 1.5

        resultado = analizar_calidad_integracion(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Diferencias temporales faltantes o inválidas"
            ]
        )

        self.assertFalse(
            resultado.loc[
                1,
                "Diferencias temporales faltantes o inválidas"
            ]
        )

    def test_diferencias_de_magnitud(self):
        """Detecta diferencias superiores a un punto."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "diferencia_magnitud"] = -1.5

        resultado = analizar_calidad_integracion(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Diferencias de magnitud faltantes o inválidas"
            ]
        )

    def test_distancias_invalidas(self):
        """Detecta distancias negativas o mayores a 100 km."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "distancia_km"] = -5
        dataframe.loc[1, "distancia_km"] = 101

        resultado = analizar_calidad_integracion(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Distancias faltantes o inválidas"
            ]
        )

        self.assertTrue(
            resultado.loc[
                1,
                "Distancias faltantes o inválidas"
            ]
        )

    def test_coordenadas_fuera_de_rango(self):
        """Detecta coordenadas geográficas inválidas."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "tsunami_latitud"] = 95
        dataframe.loc[1, "terremoto_longitud"] = 200

        resultado = analizar_calidad_integracion(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Coordenadas del tsunami faltantes o inválidas"
            ]
        )

        self.assertTrue(
            resultado.loc[
                1,
                "Coordenadas del terremoto faltantes o inválidas"
            ]
        )


    def test_identificadores_tsunami_duplicados(self):
        """Detecta identificadores de tsunami repetidos."""

        dataframe = self.dataframe.copy()
        dataframe.loc[1, "tsunami_id"] = 100

        resultado = analizar_calidad_integracion(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Identificadores de tsunami duplicados"
            ]
        )

        self.assertTrue(
            resultado.loc[
                1,
                "Identificadores de tsunami duplicados"
            ]
        )

    def test_identificadores_noaa_duplicados(self):
        """Detecta identificadores NOAA repetidos."""

        dataframe = self.dataframe.copy()
        dataframe.loc[1, "noaa_id"] = 1000

        resultado = analizar_calidad_integracion(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Identificadores NOAA duplicados"
            ]
        )

        self.assertTrue(
            resultado.loc[
                1,
                "Identificadores NOAA duplicados"
            ]
        )

    def test_anios_fuera_del_periodo(self):
        """Detecta años faltantes y fuera del período."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "tsunami_anio"] = 1949
        dataframe.loc[1, "tsunami_anio"] = 2027

        resultado = analizar_calidad_integracion(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Años faltantes o fuera del período"
            ]
        )

        self.assertTrue(
            resultado.loc[
                1,
                "Años faltantes o fuera del período"
            ]
        )

    def test_magnitudes_fuera_del_rango(self):
        """Detecta magnitudes USGS inferiores o superiores al rango."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "magnitud_usgs"] = 4.5
        dataframe.loc[1, "magnitud_usgs"] = 9.6

        resultado = analizar_calidad_integracion(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Magnitudes USGS fuera del rango"
            ]
        )

        self.assertTrue(
            resultado.loc[
                1,
                "Magnitudes USGS fuera del rango"
            ]
        )

    def test_valores_numericos_faltantes(self):
        """Detecta valores numéricos necesarios para la correspondencia."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "distancia_km"] = None
        dataframe.loc[1, "diferencia_horas"] = None
        dataframe.loc[2, "diferencia_magnitud"] = None

        resultado = analizar_calidad_integracion(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Distancias faltantes o inválidas"
            ]
        )

        self.assertTrue(
            resultado.loc[
                1,
                "Diferencias temporales faltantes o inválidas"
            ]
        )

        self.assertTrue(
            resultado.loc[
                2,
                "Diferencias de magnitud faltantes o inválidas"
            ]
        )


if __name__ == "__main__":
    unittest.main()
