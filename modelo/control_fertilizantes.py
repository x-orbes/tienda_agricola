from datetime import date

from modelo.producto_control import ProductoControl
from modelo.validaciones import validar_fecha


class ControlFertilizantes(ProductoControl):
    """Producto de Control de Fertilizantes, con la fecha de su última aplicación."""

    def __init__(self, registro_ica: str, nombre: str, frecuencia_aplicacion: int,
                 valor: float, fecha_ultima_aplicacion: date):
        super().__init__(registro_ica, nombre, frecuencia_aplicacion, valor)
        self.fecha_ultima_aplicacion = validar_fecha(fecha_ultima_aplicacion, "fecha_ultima_aplicacion")
