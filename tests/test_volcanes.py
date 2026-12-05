
"""Pruebas para la carga y calidad de los datos volcánicos."""

import unittest

import pandas as pd

from geotero.volcanes import cargar_volcanes
from geotero.analisis_calidad_volcanes import (
    analizar_calidad_volcanes
)


class TestCargarVolcanes(unittest.TestCase):
    """Comprueba la carga del histórico de volcanes."""

    def test_cargar_volcanes_devuelve_dataframe(self):
        dataframe = cargar_volcanes()

        self.assertIsInstance(dataframe, pd.DataFrame)

    def test_cargar_volcanes_contiene_columnas_principales(self):
        dataframe = cargar_volcanes()

        columnas_esperadas = [
            "volcano_id",
            "volcano_name",
            "eruption_id",
            "start_year",
            "vei",
            "latitude",
            "longitude"
        ]

        for columna in columnas_esperadas:
            with self.subTest(columna=columna):
                self.assertIn(columna, dataframe.columns)

    def test_cargar_volcanes_no_esta_vacio(self):
        dataframe = cargar_volcanes()

        self.assertGreater(len(dataframe), 0)


class TestAnalizarCalidadVolcanes(unittest.TestCase):
    """Comprueba los controles de calidad de los volcanes."""

    def setUp(self):
        """Prepara registros de ejemplo para las pruebas."""

        self.dataframe = pd.DataFrame({
            "volcano_id": [1, 2, 3],
            "volcano_name": [
                "Volcan A",
                "Volcan B",
                "Volcan C"
            ],
            "eruption_id": [101, 102, 103],
            "start_year": [2000, 2010, 2020],
            "vei": [2, 4, 6],
            "latitude": [-30.0, 10.0, 45.0],
            "longitude": [-70.0, 20.0, 100.0]
        })

    def test_registros_correctos(self):
        """Comprueba que los registros válidos no tengan observaciones."""

        resultado = analizar_calidad_volcanes(self.dataframe)

        self.assertFalse(resultado.any().any())

    def test_identificador_volcan_faltante(self):
        """Detecta identificadores de volcanes faltantes."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "volcano_id"] = None

        resultado = analizar_calidad_volcanes(dataframe)

        self.assertTrue(
            resultado.loc[0, "Identificadores de volcán faltantes"]
        )

    def test_identificador_erupcion_faltante(self):
        """Detecta identificadores de erupción faltantes."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "eruption_id"] = None

        resultado = analizar_calidad_volcanes(dataframe)

        self.assertTrue(
            resultado.loc[0, "Identificadores de erupción faltantes"]
        )

    def test_identificadores_erupcion_duplicados(self):
        """Detecta todos los registros con erupciones duplicadas."""

        dataframe = self.dataframe.copy()
        dataframe.loc[1, "eruption_id"] = 101

        resultado = analizar_calidad_volcanes(dataframe)

        self.assertTrue(
            resultado.loc[0, "Identificadores de erupción duplicados"]
        )

        self.assertTrue(
            resultado.loc[1, "Identificadores de erupción duplicados"]
        )

    def test_anios_faltantes_y_anteriores_a_1950(self):
        """Detecta años faltantes y anteriores al período analizado."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "start_year"] = None
        dataframe.loc[1, "start_year"] = 1949

        resultado = analizar_calidad_volcanes(dataframe)

        self.assertTrue(
            resultado.loc[0, "Años de inicio faltantes"]
        )

        self.assertTrue(
            resultado.loc[1, "Años anteriores a 1950"]
        )

    def test_vei_fuera_de_rango(self):
        """Detecta valores VEI fuera del rango permitido."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "vei"] = 9

        resultado = analizar_calidad_volcanes(dataframe)

        self.assertTrue(
            resultado.loc[0, "VEI fuera de rango"]
        )

    def test_coordenadas_faltantes_o_fuera_de_rango(self):
        """Detecta coordenadas faltantes o fuera de rango."""

        dataframe = self.dataframe.copy()
        dataframe.loc[0, "latitude"] = None
        dataframe.loc[1, "latitude"] = 95
        dataframe.loc[2, "longitude"] = 200

        resultado = analizar_calidad_volcanes(dataframe)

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


if __name__ == "__main__":
    unittest.main()
