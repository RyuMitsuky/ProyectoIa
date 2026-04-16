from gestionar_json import cargar
from validaciones import validar_menu, validar_entero

CLAVE_NO_ENCONTRADA = "Clave no encontrada"


def stock_minimo():
    """Muestra herramientas con cantidad igual o menor al stock mínimo indicado."""
    registros = cargar("herramientas.json")
    if not registros:
        print("No se puede buscar porque no hay registros")
        return
    stock = validar_entero(
        "Ingrese la cantidad stock minimo que se encuentre disponible en las herramientas que desea buscar: "
    )
    encontrado = False
    for elemento in registros:
        if elemento.get("cantidad", 0) <= stock:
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
            encontrado = True
    if not encontrado:
        print("NO SE ENCONTRÓ NINGÚN STOCK CON ESA CANTIDAD MINIMA: ", stock)


def activos_completados():
    """Muestra préstamos filtrados por estado: en proceso o completados."""
    registros = cargar("prestamos.json")
    if not registros:
        print("No se puede buscar porque no hay registros")
        return
    op = validar_menu(
        """
                        1. En proceso
                        2. Completados
                        """,
        1,
        2,
    )
    match op:
        case 1:
            estado_buscado = "En proceso"
            mensaje_vacio = "NO SE ENCONTRO NINGUN PRESTAMO EN ESTADO DE: EN PROCESO"
        case 2:
            estado_buscado = None
            mensaje_vacio = (
                "NO SE ENCONTRÓ NINGUN PRESTAMO EN ESTADO: COMPLETADA O RECHAZADA"
            )

    encontrado = False
    for elemento in registros:
        estado = elemento.get("estado", "")
        mostrar = (
            estado == estado_buscado if op == 1 else estado in ("Aceptada", "Rechazada")
        )
        if mostrar:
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
            encontrado = True
    if not encontrado:
        print(mensaje_vacio)


def historial_usuarios():
    """Muestra el historial de préstamos de un usuario por su ID."""
    registros = cargar("prestamos.json")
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
                    Estado:         {elemento.get('estado', CLAVE_NO_ENCONTRADA)}
                    Observaciones:  {elemento.get('observaciones', CLAVE_NO_ENCONTRADA)}
                    """)


def herramienta_mas_usada():
    """Muestra el conteo de préstamos por herramienta."""
    herramientas_list = cargar("herramientas.json")
    registros = cargar("prestamos.json")
    if not registros:
        print("No hay registros en este momento")
        return
    resultados = []
    for herramienta in herramientas_list:
        contador = sum(
            1
            for prestamo in registros
            if herramienta["id"] == prestamo["herramienta"]["id"]
        )
        if contador > 0:
            resultados.append(
                f"{herramienta['id']}, {herramienta['nombre']} = {contador}\n"
            )
    print(*resultados, sep="")


def usuario_mas_usado():
    """Muestra el conteo de préstamos por usuario."""
    usuarios_list = cargar("usuarios.json")
    registros = cargar("prestamos.json")
    if not registros:
        print("No hay registros en este momento")
        return
    resultados = []
    for usuario in usuarios_list:
        contador = sum(
            1 for prestamo in registros if usuario["id"] == prestamo["usuario"]["id"]
        )
        if contador > 0:
            resultados.append(
                f"{usuario['id']}, {usuario['nombre']} {usuario['apellido']} = {contador}\n"
            )
    print(*resultados, sep="")
