
"""Pruebas para la carga y calidad de los datos de tsunamis."""

import unittest

import pandas as pd

from geotero.tsunamis import cargar_tsunamis
from geotero.analisis_calidad_tsunamis import (
    analizar_calidad_tsunamis
)


class TestCargarTsunamis(unittest.TestCase):
    """Comprueba la carga del histórico de tsunamis."""

    def test_cargar_tsunamis_devuelve_dataframe(self):
        dataframe = cargar_tsunamis()

        self.assertIsInstance(dataframe, pd.DataFrame)

    def test_cargar_tsunamis_contiene_columnas_principales(self):
        dataframe = cargar_tsunamis()

        columnas_esperadas = [
            "id",
            "year",
            "eventValidity",
            "causeCode",
            "latitude",
            "longitude",
            "maxWaterHeight"
        ]

        for columna in columnas_esperadas:
            with self.subTest(columna=columna):
                self.assertIn(columna, dataframe.columns)

    def test_cargar_tsunamis_no_esta_vacio(self):
        dataframe = cargar_tsunamis()

        self.assertGreater(len(dataframe), 0)


class TestAnalizarCalidadTsunamis(unittest.TestCase):
    """Comprueba los controles de calidad de los tsunamis."""

    def setUp(self):
        """Prepara registros de ejemplo para las pruebas."""

        self.dataframe = pd.DataFrame({
            "id": [1, 2, 3],
            "year": [2000, 2010, 2020],
            "eventValidity": [4, 3, 4],
            "causeCode": [1, 5, 8],
            "latitude": [-30.0, 10.0, 45.0],
            "longitude": [-70.0, 20.0, 100.0],
            "maxWaterHeight": [2.5, 5.0, 10.0]
        })

    def test_registros_correctos(self):
        """Comprueba que los registros válidos no tengan observaciones."""

        resultado = analizar_calidad_tsunamis(self.dataframe)

        self.assertFalse(resultado.any().any())

    def test_identificador_faltante(self):
        """Detecta identificadores faltantes."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "id"] = None

        resultado = analizar_calidad_tsunamis(dataframe)

        self.assertTrue(
            resultado.loc[0, "Identificadores faltantes"]
        )

    def test_identificadores_duplicados(self):
        """Detecta todos los registros con identificadores duplicados."""

        dataframe = self.dataframe.copy()
        dataframe.loc[1, "id"] = 1

        resultado = analizar_calidad_tsunamis(dataframe)

        self.assertTrue(
            resultado.loc[0, "Identificadores duplicados"]
        )

        self.assertTrue(
            resultado.loc[1, "Identificadores duplicados"]
        )

    def test_anios_faltantes_y_fuera_del_periodo(self):
        """Detecta años faltantes y fuera del período analizado."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "year"] = None
        dataframe.loc[1, "year"] = 1949
        dataframe.loc[2, "year"] = 2027

        resultado = analizar_calidad_tsunamis(dataframe)

        self.assertTrue(
            resultado.loc[0, "Años faltantes"]
        )

        self.assertTrue(
            resultado.loc[1, "Años fuera del período"]
        )

        self.assertTrue(
            resultado.loc[2, "Años fuera del período"]
        )

    def test_codigo_causa_invalido(self):
        """Detecta códigos de causa fuera del rango permitido."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "causeCode"] = 11

        resultado = analizar_calidad_tsunamis(dataframe)

        self.assertTrue(
            resultado.loc[0, "Códigos de causa inválidos"]
        )

    def test_coordenadas_faltantes_o_fuera_de_rango(self):
        """Detecta coordenadas faltantes o fuera de rango."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "latitude"] = None
        dataframe.loc[1, "latitude"] = 95
        dataframe.loc[2, "longitude"] = 200

        resultado = analizar_calidad_tsunamis(dataframe)

        self.assertTrue(
            resultado.loc[
                0,
                "Latitudes faltantes o fuera de rango"
            ]
        )

        self.assertTrue(
            resultado.loc[
                1,
                "Latitudes faltantes o fuera de rango"
            ]
        )

        self.assertTrue(
            resultado.loc[
                2,
                "Longitudes faltantes o fuera de rango"
            ]
        )

    def test_altura_de_ola_negativa(self):
        """Detecta alturas de ola negativas."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "maxWaterHeight"] = -1.5

        resultado = analizar_calidad_tsunamis(dataframe)

        self.assertTrue(
            resultado.loc[0, "Alturas de ola negativas"]
        )


if __name__ == "__main__":
    unittest.main()
