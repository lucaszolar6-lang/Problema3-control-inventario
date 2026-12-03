
# Proyecto: Sistema de control de inventario
# Curso: Matemática Discreta
# Problema 3: Control de inventario

# Funcion para verificar el inventario y calcular
# la cantidad de productos que se deben reabastecer.

def verificar_inventario(inventario):

    print("\n========== REPORTE DE INVENTARIO ==========")

    # Recorrer los productos de la matriz
    for producto in inventario:

        codigo = producto[0]
        nombre = producto[1]
        stock_actual = producto[2]
        stock_minimo = producto[3]

        print("\nCodigo:", codigo)
        print("Producto:", nombre)
        print("Stock actual:", stock_actual)
        print("Stock minimo:", stock_minimo)

        # Condicion para verificar si necesita reabastecimiento
        if stock_actual < stock_minimo:

            cantidad = stock_minimo - stock_actual

            print("Estado: NECESITA REABASTECIMIENTO")
            print("Cantidad necesaria:", cantidad)

        else:

            print("Estado: INVENTARIO SUFICIENTE")
            print("Cantidad necesaria: 0")

    print("\n===========================================")


# Matriz de inventario con cinco productos
# Cada fila contiene: codigo, nombre, stock actual, stock minimo

inventario = [
    [101, "Arroz", 10, 20],
    [102, "Azucar", 25, 15],
    [103, "Aceite", 5, 12],
    [104, "Cafe", 8, 10],
    [105, "Leche", 30, 20]
]


# Ejecutar la funcion principal
verificar_inventario(inventario)
