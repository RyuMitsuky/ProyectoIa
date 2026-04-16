import os
import json


def cargar(nombre_archivo):
    """Carga y retorna el contenido de un archivo JSON como lista."""
    try:
        if os.path.exists(nombre_archivo):
            with open(nombre_archivo, "r") as archivo:
                return json.load(archivo)
        else:
            return []
    except json.JSONDecodeError as ex:
        print(ex)


def guardar(nombre_archivo, lista_datos):
    """Guarda una lista de datos en un archivo JSON."""
    with open(nombre_archivo, "w") as archivo:
        json.dump(lista_datos, archivo, indent=4)


def generar_id(datos):
    """Genera un ID autoincremental basado en el último registro."""
    if not datos:
        return 1
    return datos[-1].get("id", 0) + 1
