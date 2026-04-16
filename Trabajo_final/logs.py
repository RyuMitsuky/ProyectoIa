from gestionar_txt import guardar_txt
from datetime import datetime


def historial(mensaje):
    """Registra una acción con fecha y hora en el historial."""
    fecha = str(datetime.now())
    accion = mensaje + " en la fecha de " + fecha
    print(accion)
    guardar_txt("historial.txt", accion)
