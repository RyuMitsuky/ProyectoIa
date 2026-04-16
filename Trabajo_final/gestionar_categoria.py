from validaciones import validar_menu, validar_texto, validar_entero
from gestionar_json import cargar, guardar, generar_id

NOMBRE_ARCHIVO = "categorias.json"
CLAVE_NO_ENCONTRADA = "Clave no encontrada"


def _buscar_por_id(registros, id_buscar):
    """Busca y retorna un elemento por su ID, o None si no existe."""
    for elemento in registros:
        if elemento.get("id") == id_buscar:
            return elemento
    return None


def guardar_categoria():
    """Registra una nueva categoría en el archivo JSON."""
    registros = cargar(NOMBRE_ARCHIVO)
    nuevo_registro = {}
    nuevo_registro["id"] = generar_id(registros)
    nuevo_registro["nombre"] = validar_texto(
        "Ingrese la categoria de la herramienta: ", 1, 30
    )
    registros.append(nuevo_registro)
    guardar(NOMBRE_ARCHIVO, registros)
    print("DATOS GUARDADOS CORRECTAMENTE!")


def listar_categoria():
    """Lista todas las categorías registradas."""
    registros = cargar(NOMBRE_ARCHIVO)
    for elemento in registros:
        print(f"""
            *********************************************************
            id:             {elemento.get('id', CLAVE_NO_ENCONTRADA)}
            categoria:      {elemento.get('nombre', CLAVE_NO_ENCONTRADA)}
            """)


def buscar_categoria():
    """Busca y muestra una categoría por su ID."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede buscar porque no hay registros")
        return
    id_buscar = validar_entero("Ingrese el id a buscar: ")
    elemento = _buscar_por_id(registros, id_buscar)
    if elemento:
        print(f"""
                    ****************************
                    ID:             {elemento.get('id', CLAVE_NO_ENCONTRADA)}
                    Categoria:      {elemento.get('nombre', CLAVE_NO_ENCONTRADA)}
                    """)
    else:
        print("NO SE ENCONTRÓ EL ID: ", id_buscar)


def validar_categoria(id_categoria):
    """Retorna un diccionario con los datos de la categoría si existe, o False."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede validar porque no hay registros")
        return False
    elemento = _buscar_por_id(registros, id_categoria)
    if elemento:
        return {
            "id": elemento.get("id", CLAVE_NO_ENCONTRADA),
            "categoria": elemento.get("nombre", CLAVE_NO_ENCONTRADA),
        }
    return False


def actualizar_categoria():
    """Actualiza el nombre de una categoría existente."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede actualizar porque no hay registros")
        return
    listar_categoria()
    id_buscar = validar_entero("Ingrese el id a actualizar: ")
    elemento = _buscar_por_id(registros, id_buscar)
    if elemento:
        op_actualizar = validar_menu(
            """
                                    1. Nombre Categoria.
                                    2. Cancelar   
                                        """,
            1,
            2,
        )
        match op_actualizar:
            case 1:
                elemento["nombre"] = validar_texto("Ingrese la categoria: ", 1, 20)
            case 2:
                print("Operación cancelada!")
        guardar(NOMBRE_ARCHIVO, registros)
        print("DATO ACTUALIZADO!")
    else:
        print("NO SE ENCONTRÓ EL ID: ", id_buscar)


def eliminar_categoria():
    """Elimina una categoría existente por su ID."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede eliminar porque no hay registros")
        return
    listar_categoria()
    id_buscar = validar_entero("Ingrese el id a eliminar: ")
    elemento = _buscar_por_id(registros, id_buscar)
    if elemento:
        print(
            f"{elemento.get('nombre', CLAVE_NO_ENCONTRADA)} ya no esta entre nosotros!"
        )
        registros.remove(elemento)
        guardar(NOMBRE_ARCHIVO, registros)
    else:
        print("NO SE ENCONTRÓ EL ID: ", id_buscar)
