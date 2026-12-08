#Simular el cálculo del precio final de un producto con IVA aplicado, como lo haría un módulo de negocio en un sistema de punto de venta o e-commerce

def aplica_iva(precio: float) -> float:
    """ Función que calcula el precio final con iva de un producto """
    if precio < 0:
        print("El precio no puede ser negativo")

    iva = 1.16
    return precio * iva

precio_producto = 206
print(f"El precio del producto sin iva: {precio_producto}")
print(f"El precio del producto más IVA: {aplica_iva(precio_producto):.2f}")
