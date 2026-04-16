import os


def cargar_txt(nombre_archivo):
    """Carga y retorna el contenido de un archivo de texto."""
    try:
        if os.path.exists(nombre_archivo):
            with open(nombre_archivo, "r", encoding="utf-8") as archivo:
                return archivo.read()
        else:
            return ""
    except Exception as error:
        print(f"{error}, Hay un error en la funcion de cargar txt")


def guardar_txt(nombre_archivo, mensaje):
    """Agrega un mensaje al final de un archivo de texto."""
    with open(nombre_archivo, "a", encoding="utf-8") as archivo:
        archivo.write(mensaje + "\n")
