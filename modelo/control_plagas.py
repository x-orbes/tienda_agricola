from modelo.producto_control import ProductoControl
from modelo.validaciones import validar_entero_positivo


class ControlPlagas(ProductoControl):
    """Producto de Control de Plagas.

    periodo_carencia: días que deben pasar entre la última aplicación y la cosecha.
    """

    def __init__(self, registro_ica: str, nombre: str, frecuencia_aplicacion: int,
                 valor: float, periodo_carencia: int):
        super().__init__(registro_ica, nombre, frecuencia_aplicacion, valor)
        self.periodo_carencia = validar_entero_positivo(periodo_carencia, "periodo_carencia")
