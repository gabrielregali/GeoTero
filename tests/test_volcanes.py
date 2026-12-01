
"""Pruebas para la carga del histórico de volcanes."""

import unittest
import pandas as pd

from geotero.volcanes import cargar_volcanes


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


if __name__ == "__main__":
    unittest.main()
