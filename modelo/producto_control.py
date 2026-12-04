from modelo.producto import Producto
from modelo.validaciones import validar_texto, validar_entero_positivo


class ProductoControl(Producto):
    """Producto de Control: registro ICA, nombre, frecuencia de aplicación (días) y valor."""

    def __init__(self, registro_ica: str, nombre: str, frecuencia_aplicacion: int, valor: float):
        super().__init__(nombre, valor)
        self.registro_ica = validar_texto(registro_ica, "registro_ica")
        self.frecuencia_aplicacion = validar_entero_positivo(frecuencia_aplicacion, "frecuencia_aplicacion")
