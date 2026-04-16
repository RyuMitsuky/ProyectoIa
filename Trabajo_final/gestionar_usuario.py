from gestionar_json import cargar, guardar, generar_id
from validaciones import validar_entero, validar_texto, validar_menu
from transformaciones import transformar_tipo

NOMBRE_ARCHIVO = "usuarios.json"
CLAVE_NO_ENCONTRADA = "Clave no encontrada"


def _buscar_por_id(registros, id_buscar):
    """Busca y retorna un elemento por su ID, o None si no existe."""
    for elemento in registros:
        if elemento.get("id") == id_buscar:
            return elemento
    return None


def guardar_usuario():
    """Registra un nuevo usuario en el archivo JSON."""
    registros = cargar(NOMBRE_ARCHIVO)
    nuevo_registro = {}
    nuevo_registro["id"] = generar_id(registros)
    nuevo_registro["nombre"] = validar_texto("Ingrese el nombre de la persona: ", 1, 30)
    nuevo_registro["apellido"] = validar_texto(
        "Ingrese el apellido de la persona: ", 1, 30
    )
    nuevo_registro["telefono"] = validar_entero("Ingrese su numero de telefono: ")
    nuevo_registro["direccion"] = validar_texto(
        "Ingrese la dirección de residencia del usuario: ", 1, 50
    )
    tipo_id = validar_menu(
        """
                                            Seleccion el tipo de usuario:
                                            1. Residente
                                            2. Administrador
                                            """,
        1,
        2,
    )
    nuevo_registro["tipo"] = transformar_tipo(tipo_id)
    registros.append(nuevo_registro)
    guardar(NOMBRE_ARCHIVO, registros)
    print("DATOS GUARDADOS CORRECTAMENTE!")


def listar_usuario():
    """Lista todos los usuarios registrados."""
    registros = cargar(NOMBRE_ARCHIVO)
    for elemento in registros:
        print(f"""
            ****************************
            ID:             {elemento.get('id', CLAVE_NO_ENCONTRADA)}
            Nombre:         {elemento.get('nombre', CLAVE_NO_ENCONTRADA)}
            Apellido:       {elemento.get('apellido', CLAVE_NO_ENCONTRADA)}
            Telefono:       {elemento.get('telefono', CLAVE_NO_ENCONTRADA)}
            Direccion:      {elemento.get('direccion', CLAVE_NO_ENCONTRADA)}
            Tipo Usuario:   {elemento.get('tipo', CLAVE_NO_ENCONTRADA)}
            """)


def buscar_usuario():
    """Busca y muestra un usuario por su ID."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede buscar porque no hay registros")
        return
    id_buscar = validar_entero("Ingrese el id a buscar: ")
    elemento = _buscar_por_id(registros, id_buscar)
    if elemento:
        print(f"""
            ID:             {elemento.get('id', CLAVE_NO_ENCONTRADA)}
            Nombre:         {elemento.get('nombre', CLAVE_NO_ENCONTRADA)}
            Apellido:       {elemento.get('apellido', CLAVE_NO_ENCONTRADA)}
            Telefono:       {elemento.get('telefono', CLAVE_NO_ENCONTRADA)}
            Direccion:      {elemento.get('direccion', CLAVE_NO_ENCONTRADA)}
            Tipo Usuario:   {elemento.get('tipo', CLAVE_NO_ENCONTRADA)}
            """)
    else:
        print("NO SE ENCONTRÓ EL ID: ", id_buscar)


def validar_usuario(id_usuario):
    """Retorna un diccionario con los datos del usuario si existe, o None."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede validar porque no hay registros")
        return None
    elemento = _buscar_por_id(registros, id_usuario)
    if elemento:
        return {
            "id": elemento.get("id", CLAVE_NO_ENCONTRADA),
            "nombre": elemento.get("nombre", CLAVE_NO_ENCONTRADA),
            "apellido": elemento.get("apellido", CLAVE_NO_ENCONTRADA),
            "telefono": elemento.get("telefono", CLAVE_NO_ENCONTRADA),
            "direccion": elemento.get("direccion", CLAVE_NO_ENCONTRADA),
        }
    return None


def actualizar_usuario():
    """Actualiza los datos de un usuario existente."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede actualizar porque no hay registros")
        return
    listar_usuario()
    id_buscar = validar_entero("Ingrese el id a actualizar: ")
    elemento = _buscar_por_id(registros, id_buscar)
    if elemento:
        op_actualizar = validar_menu(
            """
                                    1. Nombre.
                                    2. Apellido.
                                    3. Telefono.
                                    4. Direccion
                                    5. Tipo de usuario
                                    6. Cancelar  
                                        """,
            1,
            6,
        )
        match op_actualizar:
            case 1:
                elemento["nombre"] = validar_texto("Ingrese el nombre: ", 1, 20)
            case 2:
                elemento["apellido"] = validar_texto("Ingrese el apellido: ", 1, 20)
            case 3:
                elemento["telefono"] = validar_entero("Ingrese su numero de telefono: ")
            case 4:
                elemento["direccion"] = validar_texto(
                    "Ingrese la dirección de residencia del usuario: ", 1, 50
                )
            case 5:
                tipo_id = validar_menu(
                    """
                                            Seleccion el tipo de usuario:
                                            1. Residente
                                            2. Administrador
                                            """,
                    1,
                    2,
                )
                elemento["tipo"] = transformar_tipo(tipo_id)
            case 6:
                print("Operación cancelada!")
        guardar(NOMBRE_ARCHIVO, registros)
        print("DATO ACTUALIZADO!")
    else:
        print("NO SE ENCONTRÓ EL ID: ", id_buscar)


def eliminar_usuario():
    """Elimina un usuario existente por su ID."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede eliminar porque no hay registros")
        return
    listar_usuario()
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
