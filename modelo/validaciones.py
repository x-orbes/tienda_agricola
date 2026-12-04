"""Funciones auxiliares para validar que los atributos obligatorios sean correctos."""

from datetime import date


def validar_texto(valor, nombre_atributo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"El atributo '{nombre_atributo}' es obligatorio y debe ser un texto no vacío")
    return valor.strip()


def validar_positivo(valor, nombre_atributo):
    if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor <= 0:
        raise ValueError(f"El atributo '{nombre_atributo}' es obligatorio y debe ser un número mayor que cero")
    return valor


def validar_entero_positivo(valor, nombre_atributo):
    if isinstance(valor, bool) or not isinstance(valor, int) or valor <= 0:
        raise ValueError(f"El atributo '{nombre_atributo}' es obligatorio y debe ser un entero mayor que cero")
    return valor


def validar_fecha(valor, nombre_atributo):
    if not isinstance(valor, date):
        raise ValueError(f"El atributo '{nombre_atributo}' es obligatorio y debe ser una fecha (datetime.date)")
    return valor
