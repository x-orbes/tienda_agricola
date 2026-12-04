# Tienda Agrícola: sistema de facturación (Herencia y Relaciones)

Proyecto de Programación Orientada a Objetos, Universidad Tecnológica de Pereira.

## Estructura (componentes)

```
tienda_agricola/
├── modelo/                     # Componente Modelo (una clase por archivo)
│   ├── __init__.py             # Namespace del paquete
│   ├── validaciones.py         # Validación de atributos obligatorios
│   ├── producto.py             # Producto (abstracta)
│   ├── producto_control.py     # ProductoControl  (hereda de Producto)
│   ├── control_plagas.py       # ControlPlagas    (hereda de ProductoControl)
│   ├── control_fertilizantes.py# ControlFertilizantes (hereda de ProductoControl)
│   ├── antibiotico.py          # Antibiotico      (hereda de Producto)
│   ├── factura.py              # Factura: agrega 1..* Producto
│   └── cliente.py              # Cliente: tiene 0..* Factura
├── test/                       # Componente Test (unittest)
│   ├── test_productos.py
│   └── test_factura_cliente.py
└── main.py                     # Demo para el debug
```

## Ejecutar las pruebas

Desde la carpeta `tienda_agricola`:

```
python -m unittest discover -s test -t . -v
```

## Debug

Abra `main.py`, ponga un breakpoint en la línea `print(cliente)` y ejecute en modo Debug
(VS Code o PyCharm). En el panel de variables despliegue `cliente → facturas → [i] → productos`
para ver la asociación, y abra cualquier producto para ver los atributos heredados.
