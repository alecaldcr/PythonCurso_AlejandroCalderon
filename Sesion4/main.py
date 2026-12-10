class Producto:
    """ Clase Producto: Almacena un nombre y precio de un articulo. """

    def __init__(self, nombre: str, precio: float):
        self.nombre = nombre
        self.precio = precio

    @property
    def precio(self) -> float:
        """ Getter: Permite acceder a .precio """
        return self._precio

    @precio.setter
    def precio(self, precioNuevo: float):
        """ Setter: Asigna el valor de precio """
        if precioNuevo <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        self._precio = precioNuevo

    def __str__(self) -> str:
        """ Convierte a string """
        return f"Producto: {self.nombre} | {self.precio}"

# Getter y Setter
productoRandom = Producto("Mesa", 1452.45)

print(f"Producto: {productoRandom.nombre} con un costo de {productoRandom.precio}")

productoRandom.nombre = "Laptop"
productoRandom.precio = 1500.99

print(f"Producto: {productoRandom.nombre} con un costo de {productoRandom.precio}")

# Metódos mágicos
print(f"Metódo mágico: {productoRandom}")

# Herencia
class Animal:
    def hablar(self):
        print("Animal hace un sonido")

class Perro(Animal):
    def hablar(self):
        print("Produce ladrido")

class Gato(Animal):
    def hablar(self):
        print("Reproduce maullido")

mascotas: Animal = [Perro(), Gato()]

for mascota in mascotas:
    mascota.hablar()

print("#########################################")

# Segundo ejemplo herencia - Mixin

class LogsMixin:
    def log_data(self, mensaje:str):
        print(f"Ejecución de servicio - {mensaje}")

class Cliente(LogsMixin):
    def ejecutar_proceso(self):
        print("Genera un pago")
        self.log_data("Desde cliente")

class Proveedor(LogsMixin):
    def ejecutar_venta(self):
        print("Procede con algún trigger de BD")
        self.log_data("Desde proveedor")

clienteA = Cliente()
proveedorB = Proveedor()

proveedorB.ejecutar_venta()
clienteA.ejecutar_proceso( )

print("#########################################")

class Motor:
    def __init__(self, tipo: str):
        self.tipo = tipo

class Rueda:
    def __init__(self, tamanio: int):
        self.tamanio = tamanio

class Auto:
    def __init__(self, motor: Motor, rueda: list[Rueda]):
        self.motor = motor
        self.rueda = rueda

    def encender(self, signal: bool) -> str:
        if signal == True:
            return print("Vehículo encendido")
        else:
            return print("Vehículo apagado")        

motor = Motor("V6")
ruedas = [Rueda(15), Rueda(15), Rueda(15), Rueda(15)]

carro = Auto(motor, ruedas)
carro.encender(False)

print("#######################################")

## Dataclass
from dataclasses import dataclass

@dataclass
class ProdcutoDto:
    nombre: str
    precio: float

productoDto = ProdcutoDto("Teclado", 345.99)

print(f"Producto de dataclass: {productoDto.nombre}")

print("\nPatrones de diseño en Python\t\n")

#Singleton
print("Singleton\n")

class Singleton:
    _instancia = None

    def __new__(cls, *arg, **kargs):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia

objeto1 = Singleton()
objeto2 = Singleton()

print(objeto1 is objeto2)

print("\nDecorator")

### Inyección de dependencias

### Contendor manual

class Contenedor:
    def __init__(self):
        self._registro = {}

    def registrar(self, nombre, proveedor):
        return self._registro[nombre] == proveedor

    def resuelve(self, nombre):
        return self._registro[nombre]()

class Logger:
    def info(self, msg):
        print(f"[INFO] -- {msg}")

class ServicioOrden:
    def __init__(self, logger):
        self.logger = logger

    def procesar(self):
        self.logger.info("Procesando orden...")

### Instanciación

servicio_orden = ServicioOrden(Logger())

contenedor = Contenedor()
contenedor.registrar("logger", lambda: Logger())
contenedor.registrar("servicio_orden", lambda: ServicioOrden(contenedor.resuelve("logger")))

servicio_orden_inyectado = contenedor.resuelve("servicio_orden")
servicio_orden_inyectado.procesar()

service_orden_inyectado2 = contenedor.resuelve("servicio_orden")
service_orden_inyectado3 = contenedor.resuelve("servicio_orden")