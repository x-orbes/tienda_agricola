"""Componente Modelo: clases del dominio de la tienda agrícola (una clase por archivo)."""

from modelo.producto import Producto
from modelo.producto_control import ProductoControl
from modelo.control_plagas import ControlPlagas
from modelo.control_fertilizantes import ControlFertilizantes
from modelo.antibiotico import Antibiotico
from modelo.factura import Factura
from modelo.cliente import Cliente

__all__ = [
    "Producto",
    "ProductoControl",
    "ControlPlagas",
    "ControlFertilizantes",
    "Antibiotico",
    "Factura",
    "Cliente",
]
