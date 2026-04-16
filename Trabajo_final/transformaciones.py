from validaciones import validar_entero, validar_texto
from datetime import date
from gestionar_json import cargar, guardar
from logs import historial


def transformar_estado(estado):
    """Convierte un ID de estado en su representación textual."""
    if estado == 1:
        return "Activo"
    elif estado == 2:
        return "En reparación"
    else:
        return "Inactiva"


def transformar_tipo(tipo):
    """Convierte un ID de tipo de usuario en su representación textual."""
    if tipo == 1:
        return "Residente"
    else:
        return "Administrador"


def solicitar_fecha_inicio():
    """Solicita y retorna una fecha de inicio ingresada por el usuario."""
    anio = validar_entero("Ingrese el año de la solicitud: ")
    mes = validar_entero("Ingrese el mes de la solicitud: ")
    dia = validar_entero("Ingrese el dia de la solicitud: ")
    return date(anio, mes, dia)


def gestionar(id_herramienta, elemento):
    """Aprueba o rechaza un préstamo según el stock disponible."""
    registros = cargar("herramientas.json")
    for herramienta in registros:
        if herramienta.get("id", None) == id_herramienta:
            cantidad_disponible = herramienta.get("cantidad", 0)
            cantidad_solicitada = elemento.get("cantidad", 0)
            if cantidad_disponible >= cantidad_solicitada:
                herramienta["cantidad"] = cantidad_disponible - cantidad_solicitada
                elemento["estado"] = "Aceptada"
                elemento["observaciones"] = (
                    "Se aprueba la solicitud, NO olvides devolver la herramienta en su fecha destinada"
                )
                print(
                    f"Se acepta la solicitud. Quedan {herramienta['cantidad']} unidades en Stock"
                )
                guardar("herramientas.json", registros)
            else:
                elemento["estado"] = "Rechazada"
                elemento["observaciones"] = "Se rechaza por no haber stock disponible"
                print(
                    "No se puede gestionar esta solicitud debido a que no hay suficiente Stock"
                )
                historial(
                    "Se solicito un prestamo de herramienta pero fue rechazado por no haber suficiente stock"
                )


def rechazar(elemento):
    """Registra el rechazo de un préstamo con el motivo indicado."""
    elemento["observaciones"] = validar_texto(
        "Ingrese el motivo por el cual rechaza la solicitud de prestamo: ", 1, 100
    )
    elemento["estado"] = "Rechazada"
