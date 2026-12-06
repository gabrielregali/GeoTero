
"""Pruebas para las funciones de procesamiento de terremotos."""

import json
import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

import pandas as pd

from geotero.terremotos import (
    cargar_datos_originales,
    convertir_a_dataframe,
    guardar_dataframe,
    guardar_datos_originales,
    procesar_anio,
    descargar_historico
)


class TestConvertirDataframe(unittest.TestCase):
    """Pruebas de conversión y validación de eventos sísmicos."""

    def test_convertir_evento_correctamente(self):
        """Comprueba la conversión de un evento válido."""

        datos = {
            "features": [
                {
                    "id": "us7000test",
                    "properties": {
                        "time": 1767225600000,
                        "mag": 5.5,
                        "place": "Test location"
                    },
                    "geometry": {
                        "coordinates": [-70.0, -30.0, 100.0]
                    }
                }
            ]
        }

        dataframe = convertir_a_dataframe(datos)

        self.assertEqual(len(dataframe), 1)
        self.assertEqual(len(dataframe.columns), 20)
        self.assertEqual(dataframe.iloc[0]["id"], "us7000test")
        self.assertEqual(dataframe.iloc[0]["magnitud"], 5.5)
        self.assertEqual(dataframe.iloc[0]["anio"], 2026)

    def test_rechazar_evento_incorrecto(self):
        """Comprueba que se rechacen eventos que no son diccionarios."""

        datos = {"features": ["evento incorrecto"]}

        with self.assertRaises(ValueError):
            convertir_a_dataframe(datos)

    def test_rechazar_timestamp_incorrecto(self):
        """Comprueba que se rechacen timestamps no numéricos."""

        datos = {
            "features": [
                {
                    "properties": {
                        "time": "fecha incorrecta"
                    }
                }
            ]
        }

        with self.assertRaises(ValueError):
            convertir_a_dataframe(datos)

    def test_rechazar_coordenadas_no_numericas(self):
        """Comprueba que se rechacen coordenadas no numéricas."""

        datos = {
            "features": [
                {
                    "properties": {
                        "time": 1767225600000
                    },
                    "geometry": {
                        "coordinates": ["oeste", 10, 20]
                    }
                }
            ]
        }

        with self.assertRaises(ValueError):
            convertir_a_dataframe(datos)


class TestArchivosTerremotos(unittest.TestCase):
    """Pruebas de lectura y escritura de archivos sísmicos."""

    def test_guardar_y_cargar_json(self):
        """Comprueba que se pueda guardar y recuperar un JSON."""

        datos = {
            "features": [
                {"id": "us7000test"}
            ]
        }

        with tempfile.TemporaryDirectory() as carpeta:
            ruta_archivo = Path(carpeta) / "terremotos.json"

            guardar_datos_originales(datos, ruta_archivo)
            datos_recuperados = cargar_datos_originales(ruta_archivo)

            self.assertEqual(datos_recuperados, datos)

    def test_rechazar_json_invalido(self):
        """Comprueba que se rechace un archivo JSON dañado."""

        with tempfile.TemporaryDirectory() as carpeta:
            ruta_archivo = Path(carpeta) / "terremotos.json"

            with open(ruta_archivo, "w", encoding="utf-8") as archivo:
                archivo.write("{json incorrecto")

            with self.assertRaises(ValueError):
                cargar_datos_originales(ruta_archivo)

    def test_guardar_dataframe_csv(self):
        """Comprueba que se pueda guardar un DataFrame en CSV."""

        dataframe = pd.DataFrame({
            "id": ["us7000test"],
            "magnitud": [5.5]
        })

        with tempfile.TemporaryDirectory() as carpeta:
            ruta_archivo = Path(carpeta) / "terremotos.csv"

            guardar_dataframe(dataframe, ruta_archivo)

            dataframe_recuperado = pd.read_csv(ruta_archivo)

            self.assertEqual(len(dataframe_recuperado), 1)
            self.assertEqual(
                dataframe_recuperado.iloc[0]["id"],
                "us7000test"
            )
            self.assertEqual(
                dataframe_recuperado.iloc[0]["magnitud"],
                5.5
            )


class TestValidacionesTerremotos(unittest.TestCase):
    """Pruebas de validación de datos y años."""

    def test_rechazar_json_no_diccionario(self):
        """Comprueba que no se guarden datos que no sean diccionarios."""

        with tempfile.TemporaryDirectory() as carpeta:
            ruta_archivo = Path(carpeta) / "terremotos.json"

            with self.assertRaises(ValueError):
                guardar_datos_originales(
                    ["datos incorrectos"],
                    ruta_archivo
                )

    def test_rechazar_dataframe_incorrecto(self):
        """Comprueba que se rechacen datos que no sean un DataFrame."""

        with tempfile.TemporaryDirectory() as carpeta:
            ruta_archivo = Path(carpeta) / "terremotos.csv"

            with self.assertRaises(TypeError):
                guardar_dataframe(
                    ["datos incorrectos"],
                    ruta_archivo
                )

    def test_rechazar_anio_menor_a_1950(self):
        """Comprueba que se rechacen años anteriores a 1950."""

        with self.assertRaises(ValueError):
            procesar_anio(1949)

    def test_rechazar_anio_futuro(self):
        """Comprueba que se rechacen años futuros."""

        from datetime import datetime, timezone

        anio_futuro = datetime.now(timezone.utc).year + 1

        with self.assertRaises(ValueError):
            procesar_anio(anio_futuro)

    def test_rechazar_anio_no_entero(self):
        """Comprueba que se rechacen años que no sean enteros."""

        with self.assertRaises(ValueError):
            procesar_anio("2025")

    def test_rechazar_periodo_invalido(self):
        """Comprueba que se rechace un período incorrecto."""

        with self.assertRaises(ValueError):
            descargar_historico(
                anio_inicio=2025,
                anio_fin=2020
            )


if __name__ == "__main__":
    unittest.main()
