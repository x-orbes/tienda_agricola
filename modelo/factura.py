from datetime import date

from modelo.producto import Producto
from modelo.validaciones import validar_fecha


class Factura:
    """Factura (o Pedido): fecha, productos comprados y valor total de la compra."""

    def __init__(self, fecha: date, productos: list):
        self.fecha = validar_fecha(fecha, "fecha")
        if not isinstance(productos, list) or not productos:
            raise ValueError("Una factura debe tener al menos un producto")
        self.productos = []
        for producto in productos:
            self.agregar_producto(producto)

    def agregar_producto(self, producto: Producto):
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar objetos de tipo Producto a la factura")
        self.productos.append(producto)

    @property
    def valor_total(self) -> float:
        return sum(producto.valor for producto in self.productos)

    def __repr__(self):
        return f"Factura(fecha={self.fecha}, productos={len(self.productos)}, valor_total={self.valor_total})"
