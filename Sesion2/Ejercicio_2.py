# Crear un decorador que imprima antes de ejecutarse y después de ejecutarse y poner el tiempo como si fueran los logs de algún servicio.

from datetime import datetime
from functools import wraps


def log(funcion):
    # Pasa la función sin que pierda su nombre original ni su documentación 
    @wraps(funcion)
    def servicio(*args, **kwargs):
        hora_inicio = datetime.now()
        print(f"[{hora_inicio}] antes de ejecutar la función")

        resultado = funcion(*args, **kwargs)

        hora_fin = datetime.now()
        print(f"[{hora_fin}] después de ejecutar la función")

        return resultado

    return servicio

@log
def inicio_sesion():
    print("Usuario ha iniciado sesión")

inicio_sesion()