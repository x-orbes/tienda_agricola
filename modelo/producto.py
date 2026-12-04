from abc import ABC

from modelo.validaciones import validar_texto, validar_positivo


class Producto(ABC):
    """Clase base abstracta de todo lo que se vende en la tienda.

    Agrupa lo que tienen en común los Productos de Control y los Antibióticos
    (nombre y valor), de modo que una Factura pueda contener ambos tipos.
    """

    def __init__(self, nombre: str, valor: float):
        self.nombre = validar_texto(nombre, "nombre")
        self.valor = validar_positivo(valor, "valor")

    def __repr__(self):
        return f"{self.__class__.__name__}(nombre={self.nombre!r}, valor={self.valor})"
