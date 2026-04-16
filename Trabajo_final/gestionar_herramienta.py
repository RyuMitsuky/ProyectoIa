from gestionar_json import cargar, guardar, generar_id
from validaciones import validar_menu, validar_entero, validar_texto
from gestionar_categoria import validar_categoria, listar_categoria
from transformaciones import transformar_estado

NOMBRE_ARCHIVO = "herramientas.json"
CLAVE_NO_ENCONTRADA = "Clave no encontrada"


def _buscar_por_id(registros, id_buscar):
    """Busca y retorna un elemento por su ID, o None si no existe."""
    for elemento in registros:
        if elemento.get("id") == id_buscar:
            return elemento
    return None


def guardar_herramienta():
    """Registra una nueva herramienta en el archivo JSON."""
    registros = cargar(NOMBRE_ARCHIVO)
    nuevo_registro = {}
    nuevo_registro["id"] = generar_id(registros)
    nuevo_registro["nombre"] = validar_texto("Ingrese el nombre: ", 1, 20)
    listar_categoria()
    id_categoria = validar_entero("Ingrese el id de la categoria: ")
    while validar_categoria(id_categoria) is False:
        id_categoria = validar_entero(
            "Error, Categoria no encontrada. Intente nuevamente: "
        )
    nuevo_registro["categoria"] = validar_categoria(id_categoria)
    nuevo_registro["cantidad"] = validar_entero(
        "Selecciona la cantidad disponible de esta herramienta: "
    )
    estado_id = validar_menu(
        """
                                            Seleccion una de las 3 opciones del estado de una herramienta:
                                            1. Activa
                                            2. Fuera de servicio
                                            3. Reparación
                                            """,
        1,
        3,
    )
    nuevo_registro["estado"] = transformar_estado(estado_id)
    nuevo_registro["precio"] = validar_entero(
        "Ingrese el valor que le costo la herramienta: "
    )
    registros.append(nuevo_registro)
    guardar(NOMBRE_ARCHIVO, registros)
    print("DATOS GUARDADOS CORRECTAMENTE!")


def listar_herramienta():
    """Lista todas las herramientas registradas."""
    registros = cargar(NOMBRE_ARCHIVO)
    for elemento in registros:
        print(f"""
            ****************************
            ID:             {elemento.get('id', CLAVE_NO_ENCONTRADA)}
            Nombre:         {elemento.get('nombre', CLAVE_NO_ENCONTRADA)}
            Id Categoria:   {elemento.get('categoria', {}).get('id', CLAVE_NO_ENCONTRADA)}
            Categoria:      {elemento.get('categoria', {}).get('categoria', CLAVE_NO_ENCONTRADA)}
            Cantidad:       {elemento.get('cantidad', CLAVE_NO_ENCONTRADA)}
            Estado:         {elemento.get('estado', CLAVE_NO_ENCONTRADA)}
            Precio:         {elemento.get('precio', CLAVE_NO_ENCONTRADA)}
            """)


def validar_herramienta(id_herramienta):
    """Retorna un diccionario con los datos de la herramienta si existe, o None."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede validar porque no hay registros")
        return None
    elemento = _buscar_por_id(registros, id_herramienta)
    if elemento:
        return {
            "id": elemento.get("id", CLAVE_NO_ENCONTRADA),
            "nombre": elemento.get("nombre", CLAVE_NO_ENCONTRADA),
            "categoria": elemento.get("categoria", {}).get(
                "categoria", CLAVE_NO_ENCONTRADA
            ),
            "estado": elemento.get("estado", CLAVE_NO_ENCONTRADA),
            "precio": elemento.get("precio", CLAVE_NO_ENCONTRADA),
            "cantidad": elemento.get("cantidad", CLAVE_NO_ENCONTRADA),
        }
    return None


def buscar_herramienta():
    """Busca y muestra una herramienta por su ID."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede buscar porque no hay registros")
        return
    id_buscar = validar_entero("Ingrese el id a buscar: ")
    elemento = _buscar_por_id(registros, id_buscar)
    if elemento:
        print(f"""
            ************************************************************
            ID:             {elemento.get('id', CLAVE_NO_ENCONTRADA)}
            Nombre:         {elemento.get('nombre', CLAVE_NO_ENCONTRADA)}
            ID Categoria:   {elemento.get('categoria', {}).get('id', CLAVE_NO_ENCONTRADA)}
            Categoria:      {elemento.get('categoria', {}).get('categoria', CLAVE_NO_ENCONTRADA)}
            Cantidad:       {elemento.get('cantidad', CLAVE_NO_ENCONTRADA)}
            Estado:         {elemento.get('estado', CLAVE_NO_ENCONTRADA)}
            Precio:         {elemento.get('precio', CLAVE_NO_ENCONTRADA)}
                    """)
    else:
        print("NO SE ENCONTRÓ EL ID: ", id_buscar)


def actualizar_herramienta():
    """Actualiza los datos de una herramienta existente."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede actualizar porque no hay registros")
        return
    listar_herramienta()
    id_buscar = validar_entero("Ingrese el id a actualizar: ")
    elemento = _buscar_por_id(registros, id_buscar)
    if elemento:
        op_actualizar = validar_menu(
            """
                                    1. Nombre.
                                    2. Categoria.
                                    3. Estado.
                                    4. Precio
                                    5. Cantidad
                                    6. Cancelar  
                                        """,
            1,
            6,
        )
        match op_actualizar:
            case 1:
                elemento["nombre"] = validar_texto("Ingrese el nombre: ", 1, 20)
            case 2:
                listar_categoria()
                id_categoria = validar_entero("Ingrese el id de la categoria: ")
                while validar_categoria(id_categoria) is False:
                    id_categoria = validar_entero(
                        "Error, categoria no encontrada. Intente nuevamente: "
                    )
                elemento["categoria"] = validar_categoria(id_categoria)
            case 3:
                estado_id = validar_menu(
                    """
                                        Seleccion una de las 3 opciones del estado de una herramienta:
                                        1. Activa
                                        2. Fuera de servicio
                                        3. Reparación
                                        """,
                    1,
                    3,
                )
                elemento["estado"] = transformar_estado(estado_id)
            case 4:
                elemento["precio"] = validar_entero(
                    "Ingrese el valor que le costo la herramienta: "
                )
            case 5:
                elemento["cantidad"] = validar_entero(
                    "Selecciona la cantidad disponible de esta herramienta: "
                )
            case 6:
                print("Operación cancelada!")
        guardar(NOMBRE_ARCHIVO, registros)
        print("DATO ACTUALIZADO!")
    else:
        print("NO SE ENCONTRÓ EL ID: ", id_buscar)


def eliminar_herramienta():
    """Elimina una herramienta existente por su ID."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede eliminar porque no hay registros")
        return
    listar_herramienta()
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
