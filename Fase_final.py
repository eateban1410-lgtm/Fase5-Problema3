def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Determina la cantidad exacta a solicitar de un artículo según su inventario.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_reporte_reabastecimiento(matriz_inventario: list) -> None:
    """
    Recorre la matriz de inventario, calcula el pedido de cada artículo
    y muestra el listado final en consola.
    """
    print("=" * 55)
    print(f"{'NOMBRE DEL ARTÍCULO':<30} | {'CANTIDAD A PEDIR':<20}")
    print("=" * 55)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<30} | {cantidad_pedir:<20}")

    print("=" * 55)


def main():
    # Matriz inicial: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado Mecánico", 8, 15],      # Faltan 7
        ["ART-002", "Mouse Inalámbrico", 20, 20],    # Stock exacto -> Pedir 0
        ["ART-003", "Monitor 24 pulgadas", 4, 10],   # Faltan 6
        ["ART-004", "Cable HDMI 2m", 35, 15],        # Sobra stock -> Pedir 0
        ["ART-005", "Disco SSD 1TB", 2, 12],         # Faltan 10
        ["ART-006", "Memoria RAM 16GB", 9, 10]       # Falta 1
    ]

    print("\nREPORTE DE REABASTECIMIENTO DE INVENTARIO\n")
    generar_reporte_reabastecimiento(inventario)


if __name__ == "__main__":
    main()