from modelo.producto import Producto
from modelo.validaciones import validar_texto


class Antibiotico(Producto):
    """Antibiótico para animales de granja.

    dosis: entre 400 y 600 (Kg).
    tipo_animal: Bovinos, Caprinos o Porcinos.
    El precio se guarda en el atributo heredado `valor` y se expone como `precio`.
    """

    DOSIS_MINIMA = 400
    DOSIS_MAXIMA = 600
    TIPOS_ANIMAL = ("Bovinos", "Caprinos", "Porcinos")

    def __init__(self, nombre: str, dosis: float, tipo_animal: str, precio: float):
        super().__init__(nombre, precio)
        self.dosis = self._validar_dosis(dosis)
        self.tipo_animal = self._validar_tipo_animal(tipo_animal)

    @property
    def precio(self):
        return self.valor

    @classmethod
    def _validar_dosis(cls, dosis):
        if isinstance(dosis, bool) or not isinstance(dosis, (int, float)):
            raise ValueError("El atributo 'dosis' es obligatorio y debe ser numérico")
        if not cls.DOSIS_MINIMA <= dosis <= cls.DOSIS_MAXIMA:
            raise ValueError(f"La dosis debe estar entre {cls.DOSIS_MINIMA}Kg y {cls.DOSIS_MAXIMA}Kg")
        return dosis

    @classmethod
    def _validar_tipo_animal(cls, tipo_animal):
        tipo = validar_texto(tipo_animal, "tipo_animal").capitalize()
        if tipo not in cls.TIPOS_ANIMAL:
            raise ValueError(f"El tipo de animal debe ser uno de: {', '.join(cls.TIPOS_ANIMAL)}")
        return tipo
