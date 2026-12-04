"""Script de demostración. Ponga un punto de interrupción (breakpoint) en la línea
marcada y ejecútelo en modo Debug para ver la composición de los objetos:
el cliente con sus n facturas, cada factura con sus productos y, en cada
producto, los atributos heredados de Producto / ProductoControl."""

from datetime import date

from modelo import ControlPlagas, ControlFertilizantes, Antibiotico, Factura, Cliente


def main():
    plaga = ControlPlagas("ICA-1234", "Lorsban", 15, 45000, 21)
    fertilizante = ControlFertilizantes("ICA-5678", "Triple 15", 30, 98000, date(2026, 11, 20))
    antibiotico = Antibiotico("Oxitetraciclina", 500, "Bovinos", 62000)

    cliente = Cliente("Juan Pérez", "1088123456")
    cliente.agregar_factura(Factura(date(2026, 11, 1), [plaga, fertilizante]))
    cliente.agregar_factura(Factura(date(2026, 11, 15), [antibiotico]))
    cliente.agregar_factura(Factura(date(2026, 12, 3), [plaga, fertilizante, antibiotico]))

    print(cliente)  # <-- PUNTO DE INTERRUPCIÓN AQUÍ
    for factura in cliente.facturas:
        print("  ", factura)
        for producto in factura.productos:
            print("     ", producto)
    print("Total comprado:", cliente.total_compras())


if __name__ == "__main__":
    main()
