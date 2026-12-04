import unittest
from datetime import date

from modelo import (Producto, ProductoControl, ControlPlagas,
                    ControlFertilizantes, Antibiotico)


class TestControlPlagas(unittest.TestCase):

    def test_crear_control_plagas(self):
        plaga = ControlPlagas("ICA-1234", "Lorsban", 15, 45000, 21)
        self.assertEqual(plaga.registro_ica, "ICA-1234")
        self.assertEqual(plaga.nombre, "Lorsban")
        self.assertEqual(plaga.frecuencia_aplicacion, 15)
        self.assertEqual(plaga.valor, 45000)
        self.assertEqual(plaga.periodo_carencia, 21)

    def test_herencia_control_plagas(self):
        plaga = ControlPlagas("ICA-1234", "Lorsban", 15, 45000, 21)
        self.assertIsInstance(plaga, ProductoControl)
        self.assertIsInstance(plaga, Producto)

    def test_periodo_carencia_obligatorio(self):
        with self.assertRaises(ValueError):
            ControlPlagas("ICA-1234", "Lorsban", 15, 45000, None)

    def test_periodo_carencia_negativo(self):
        with self.assertRaises(ValueError):
            ControlPlagas("ICA-1234", "Lorsban", 15, 45000, -5)

    def test_registro_ica_obligatorio(self):
        with self.assertRaises(ValueError):
            ControlPlagas("", "Lorsban", 15, 45000, 21)


class TestControlFertilizantes(unittest.TestCase):

    def test_crear_control_fertilizantes(self):
        fecha = date(2026, 11, 20)
        fert = ControlFertilizantes("ICA-5678", "Triple 15", 30, 98000, fecha)
        self.assertEqual(fert.registro_ica, "ICA-5678")
        self.assertEqual(fert.frecuencia_aplicacion, 30)
        self.assertEqual(fert.fecha_ultima_aplicacion, fecha)

    def test_herencia_control_fertilizantes(self):
        fert = ControlFertilizantes("ICA-5678", "Triple 15", 30, 98000, date(2026, 11, 20))
        self.assertIsInstance(fert, ProductoControl)
        self.assertIsInstance(fert, Producto)

    def test_fecha_ultima_aplicacion_obligatoria(self):
        with self.assertRaises(ValueError):
            ControlFertilizantes("ICA-5678", "Triple 15", 30, 98000, "2026-11-20")

    def test_frecuencia_aplicacion_obligatoria(self):
        with self.assertRaises(ValueError):
            ControlFertilizantes("ICA-5678", "Triple 15", 0, 98000, date(2026, 11, 20))

    def test_valor_obligatorio(self):
        with self.assertRaises(ValueError):
            ControlFertilizantes("ICA-5678", "Triple 15", 30, None, date(2026, 11, 20))


class TestAntibiotico(unittest.TestCase):

    def test_crear_antibiotico(self):
        anti = Antibiotico("Oxitetraciclina", 500, "Bovinos", 62000)
        self.assertEqual(anti.nombre, "Oxitetraciclina")
        self.assertEqual(anti.dosis, 500)
        self.assertEqual(anti.tipo_animal, "Bovinos")
        self.assertEqual(anti.precio, 62000)

    def test_herencia_antibiotico(self):
        anti = Antibiotico("Oxitetraciclina", 500, "Bovinos", 62000)
        self.assertIsInstance(anti, Producto)
        self.assertNotIsInstance(anti, ProductoControl)

    def test_dosis_en_los_limites(self):
        self.assertEqual(Antibiotico("Penicilina", 400, "Porcinos", 30000).dosis, 400)
        self.assertEqual(Antibiotico("Penicilina", 600, "Caprinos", 30000).dosis, 600)

    def test_dosis_menor_a_400(self):
        with self.assertRaises(ValueError):
            Antibiotico("Penicilina", 399, "Porcinos", 30000)

    def test_dosis_mayor_a_600(self):
        with self.assertRaises(ValueError):
            Antibiotico("Penicilina", 601, "Porcinos", 30000)

    def test_tipo_animal_invalido(self):
        with self.assertRaises(ValueError):
            Antibiotico("Penicilina", 500, "Equinos", 30000)

    def test_tipo_animal_normaliza_mayusculas(self):
        self.assertEqual(Antibiotico("Penicilina", 500, "porcinos", 30000).tipo_animal, "Porcinos")

    def test_nombre_obligatorio(self):
        with self.assertRaises(ValueError):
            Antibiotico("   ", 500, "Bovinos", 30000)

    def test_precio_obligatorio(self):
        with self.assertRaises(ValueError):
            Antibiotico("Penicilina", 500, "Bovinos", 0)


class TestProductoAbstracto(unittest.TestCase):

    def test_producto_es_abstracto(self):
        from abc import ABC
        self.assertTrue(issubclass(Producto, ABC))


if __name__ == "__main__":
    unittest.main()
