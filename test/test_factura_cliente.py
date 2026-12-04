import unittest
from datetime import date

from modelo import (ControlPlagas, ControlFertilizantes, Antibiotico,
                    Factura, Cliente)


class BaseDatos(unittest.TestCase):

    def setUp(self):
        self.plaga = ControlPlagas("ICA-1234", "Lorsban", 15, 45000, 21)
        self.fertilizante = ControlFertilizantes("ICA-5678", "Triple 15", 30, 98000, date(2026, 11, 20))
        self.antibiotico = Antibiotico("Oxitetraciclina", 500, "Bovinos", 62000)


class TestFactura(BaseDatos):

    def test_crear_factura(self):
        factura = Factura(date(2026, 12, 3), [self.plaga, self.fertilizante])
        self.assertEqual(factura.fecha, date(2026, 12, 3))
        self.assertEqual(len(factura.productos), 2)

    def test_valor_total(self):
        factura = Factura(date(2026, 12, 3), [self.plaga, self.fertilizante, self.antibiotico])
        self.assertEqual(factura.valor_total, 45000 + 98000 + 62000)

    def test_agregar_producto_actualiza_total(self):
        factura = Factura(date(2026, 12, 3), [self.plaga])
        factura.agregar_producto(self.antibiotico)
        self.assertEqual(len(factura.productos), 2)
        self.assertEqual(factura.valor_total, 45000 + 62000)

    def test_factura_sin_productos(self):
        with self.assertRaises(ValueError):
            Factura(date(2026, 12, 3), [])

    def test_factura_sin_fecha(self):
        with self.assertRaises(ValueError):
            Factura(None, [self.plaga])

    def test_agregar_objeto_que_no_es_producto(self):
        factura = Factura(date(2026, 12, 3), [self.plaga])
        with self.assertRaises(TypeError):
            factura.agregar_producto("no soy un producto")


class TestCliente(BaseDatos):

    def test_crear_cliente(self):
        cliente = Cliente("Juan Pérez", "1088123456")
        self.assertEqual(cliente.nombre, "Juan Pérez")
        self.assertEqual(cliente.cedula, "1088123456")
        self.assertEqual(cliente.facturas, [])

    def test_cliente_con_muchas_facturas(self):
        cliente = Cliente("Juan Pérez", "1088123456")
        f1 = Factura(date(2026, 11, 1), [self.plaga])
        f2 = Factura(date(2026, 11, 15), [self.fertilizante, self.antibiotico])
        f3 = Factura(date(2026, 12, 3), [self.antibiotico])
        for factura in (f1, f2, f3):
            cliente.agregar_factura(factura)
        self.assertEqual(len(cliente.facturas), 3)
        self.assertIs(cliente.facturas[1], f2)

    def test_total_compras_cliente(self):
        cliente = Cliente("Juan Pérez", "1088123456")
        cliente.agregar_factura(Factura(date(2026, 11, 1), [self.plaga]))
        cliente.agregar_factura(Factura(date(2026, 12, 3), [self.antibiotico]))
        self.assertEqual(cliente.total_compras(), 45000 + 62000)

    def test_cliente_sin_nombre(self):
        with self.assertRaises(ValueError):
            Cliente("", "1088123456")

    def test_cliente_sin_cedula(self):
        with self.assertRaises(ValueError):
            Cliente("Juan Pérez", None)

    def test_agregar_objeto_que_no_es_factura(self):
        cliente = Cliente("Juan Pérez", "1088123456")
        with self.assertRaises(TypeError):
            cliente.agregar_factura(self.plaga)


if __name__ == "__main__":
    unittest.main()
