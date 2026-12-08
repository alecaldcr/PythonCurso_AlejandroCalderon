# Construye una lista con al menos tres productos, cada producto con un nombre, un precio en número entero y un campo de disponibilidad representado por un booleano
productos = [
    [
        "Pandero",
        980,
        True
    ],
    [
        "Piano",
        23999,
        False
    ],
    [
        "Saxofón",
        7899,
        True
    ],
    [
        "Clarín",
        2459,
        False
    ]
]

# Realiza la lógica necesaria para imprimir solo productos disponibles, y guarda al menos un producto como no disponible para imprimir y observar el comportamiento.
def buscar_disponibles(productos: list, disponible: bool) -> list:
    """ Función que realiza la búsqueda de productos según su disponibilidad """
    disponibilidad = []
    for producto in productos:
        if producto[2] == disponible:
            disponibilidad.append(producto[0])
    return disponibilidad

# Solo productos disponibles
print(f"Los productos disponibles son: {buscar_disponibles(productos, True)}")

# Primer producto no disponible
print(f"Se encontro el primer producto no disponible: {buscar_disponibles(productos, False)[0]}")

# Imprime el costo de dos unidades del primer producto de la lista.

nombre_producto = productos[0][0]
costo_dos_unidades = productos[0][1] * 2

print(f"El costo de dos unidades de: {nombre_producto} es de ${costo_dos_unidades}")