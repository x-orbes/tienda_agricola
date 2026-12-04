from modelo.factura import Factura
from modelo.validaciones import validar_texto


class Cliente:
    """Cliente habitual de la tienda, con su historial de facturas (pedidos)."""

    def __init__(self, nombre: str, cedula: str):
        self.nombre = validar_texto(nombre, "nombre")
        self.cedula = validar_texto(cedula, "cedula")
        self.facturas = []

    def agregar_factura(self, factura: Factura):
        if not isinstance(factura, Factura):
            raise TypeError("Solo se pueden asociar objetos de tipo Factura al cliente")
        self.facturas.append(factura)

    def total_compras(self) -> float:
        return sum(factura.valor_total for factura in self.facturas)

    def __repr__(self):
        return f"Cliente(nombre={self.nombre!r}, cedula={self.cedula!r}, facturas={len(self.facturas)})"
