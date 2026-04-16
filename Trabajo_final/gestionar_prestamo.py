from gestionar_json import cargar, guardar, generar_id
from gestionar_usuario import listar_usuario, validar_usuario
from validaciones import validar_entero, validar_menu
from gestionar_herramienta import listar_herramienta, validar_herramienta
from transformaciones import solicitar_fecha_inicio, gestionar, rechazar
from datetime import timedelta

NOMBRE_ARCHIVO = "prestamos.json"
CLAVE_NO_ENCONTRADA = "Clave no encontrada"


def _buscar_por_id(registros, id_buscar):
    """Busca y retorna un elemento por su ID, o None si no existe."""
    for elemento in registros:
        if elemento.get("id") == id_buscar:
            return elemento
    return None


def guardar_prestamo():
    """Registra un nuevo préstamo en el archivo JSON."""
    registros = cargar(NOMBRE_ARCHIVO)
    nuevo_registro = {}
    nuevo_registro["id"] = generar_id(registros)
    listar_usuario()
    id_usuario = validar_entero("Ingrese el id del usuario: ")
    while validar_usuario(id_usuario) is None:
        id_usuario = validar_entero(
            "Error, usuario no encontrado. Intente nuevamente: "
        )
    nuevo_registro["usuario"] = validar_usuario(id_usuario)
    listar_herramienta()
    id_herramienta = validar_entero("Ingrese el id de la herramienta: ")
    while validar_herramienta(id_herramienta) is None:
        id_herramienta = validar_entero(
            "Error, Herramienta no encontrada. Intente nuevamente: "
        )
    nuevo_registro["herramienta"] = validar_herramienta(id_herramienta)
    nuevo_registro["cantidad"] = validar_entero(
        "Ingrese la cantidad de herramientas a solicitar: "
    )
    fecha_inicio = solicitar_fecha_inicio()
    dias = validar_entero("Ingrese la cantidad de días a usar la herramienta: ")
    nuevo_registro["fecha_inicio"] = str(fecha_inicio)
    nuevo_registro["fecha_final"] = str(fecha_inicio + timedelta(days=dias))
    nuevo_registro["estado"] = "En proceso"
    nuevo_registro["observaciones"] = "Pendiente"
    registros.append(nuevo_registro)
    guardar(NOMBRE_ARCHIVO, registros)
    print("DATOS GUARDADOS CORRECTAMENTE!")
    print(f"SU ID ES {nuevo_registro['id']}, POR FAVOR GUARDELO PARA HACER SEGUIMIENTO")


def listar_prestamo():
    """Lista todos los préstamos registrados."""
    registros = cargar(NOMBRE_ARCHIVO)
    for elemento in registros:
        print(f"""
            ****************************
            ID:             {elemento.get('id', CLAVE_NO_ENCONTRADA)}
            Usuario:        {elemento.get('usuario', {}).get('nombre', CLAVE_NO_ENCONTRADA)}
            ID Usuario:     {elemento.get('usuario', {}).get('id', CLAVE_NO_ENCONTRADA)}
            Herramienta:    {elemento.get('herramienta', {}).get('nombre', CLAVE_NO_ENCONTRADA)}
            ID Herramienta: {elemento.get('herramienta', {}).get('id', CLAVE_NO_ENCONTRADA)}
            Fecha Inicio:   {elemento.get('fecha_inicio', CLAVE_NO_ENCONTRADA)}
            Fecha Entrega:  {elemento.get('fecha_final', CLAVE_NO_ENCONTRADA)}
            Cantidad:       {elemento.get('cantidad', CLAVE_NO_ENCONTRADA)}
            Estado:         {elemento.get('estado', CLAVE_NO_ENCONTRADA)}
            Observaciones:  {elemento.get('observaciones', CLAVE_NO_ENCONTRADA)}
            """)


def consultar_prestamo():
    """Muestra los préstamos asociados a un usuario por su ID."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No hay registros en este momento")
        return
    id_usuario = validar_entero(
        "Ingrese el id de su Usuario. Si no lo conoce contacte al administrador: "
    )
    for elemento in registros:
        if elemento.get("usuario", {}).get("id") == id_usuario:
            print(f"""
                    ****************************
                    ID:             {elemento.get('id', CLAVE_NO_ENCONTRADA)}
                    Usuario:        {elemento.get('usuario', {}).get('nombre', CLAVE_NO_ENCONTRADA)}
                    ID Usuario:     {elemento.get('usuario', {}).get('id', CLAVE_NO_ENCONTRADA)}
                    Herramienta:    {elemento.get('herramienta', {}).get('nombre', CLAVE_NO_ENCONTRADA)}
                    ID Herramienta: {elemento.get('herramienta', {}).get('id', CLAVE_NO_ENCONTRADA)}
                    Fecha Inicio:   {elemento.get('fecha_inicio', CLAVE_NO_ENCONTRADA)}
                    Fecha Entrega:  {elemento.get('fecha_final', CLAVE_NO_ENCONTRADA)}
                    Cantidad:       {elemento.get('cantidad', CLAVE_NO_ENCONTRADA)}
                    Estado:         {elemento.get('estado', CLAVE_NO_ENCONTRADA)}
                    Observaciones:  {elemento.get('observaciones', CLAVE_NO_ENCONTRADA)}
                    """)


def buscar_prestamo():
    """Busca y muestra un préstamo por su ID."""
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
                    Usuario:        {elemento.get('usuario', {}).get('nombre', CLAVE_NO_ENCONTRADA)}
                    ID Usuario:     {elemento.get('usuario', {}).get('id', CLAVE_NO_ENCONTRADA)}
                    Herramienta:    {elemento.get('herramienta', {}).get('nombre', CLAVE_NO_ENCONTRADA)}
                    ID Herramienta: {elemento.get('herramienta', {}).get('id', CLAVE_NO_ENCONTRADA)}
                    Fecha Inicio:   {elemento.get('fecha_inicio', CLAVE_NO_ENCONTRADA)}
                    Fecha Entrega:  {elemento.get('fecha_final', CLAVE_NO_ENCONTRADA)}
                    Estado:         {elemento.get('estado', CLAVE_NO_ENCONTRADA)}
                    Observaciones:  {elemento.get('observaciones', CLAVE_NO_ENCONTRADA)}
                    """)
    else:
        print("NO SE ENCONTRÓ EL ID: ", id_buscar)


def gestionar_prestamo():
    """Permite gestionar o rechazar un préstamo existente."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede gestionar porque no hay registros")
        return
    listar_prestamo()
    id_prestamo = validar_entero("Ingrese el id del prestamo a gestionar: ")
    elemento = _buscar_por_id(registros, id_prestamo)
    if elemento:
        op_gestionar = validar_menu(
            """
                                            Seleccione que opción desea realizar con el prestamo:
                                            1. Gestionar
                                            2. Rechazar
                                            """,
            1,
            2,
        )
        match op_gestionar:
            case 1:
                gestionar(elemento.get("herramienta", {}).get("id"), elemento)
            case 2:
                rechazar(elemento)
        guardar(NOMBRE_ARCHIVO, registros)
    else:
        print("NO SE ENCONTRÓ EL ID: ", id_prestamo)


def eliminar_prestamo():
    """Elimina un préstamo existente por su ID."""
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print("No se puede eliminar porque no hay registros")
        return
    listar_prestamo()
    id_buscar = validar_entero("Ingrese el id a eliminar: ")
    elemento = _buscar_por_id(registros, id_buscar)
    if elemento:
        print(f"{elemento.get('id', CLAVE_NO_ENCONTRADA)} ya no esta entre nosotros!")
        registros.remove(elemento)
        guardar(NOMBRE_ARCHIVO, registros)
    else:
        print("NO SE ENCONTRÓ EL ID: ", id_buscar)
