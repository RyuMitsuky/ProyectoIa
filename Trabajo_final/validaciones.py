def validar_entero(mensaje):
    """Solicita y valida un número entero positivo."""
    while True:
        try:
            valor = int(input(mensaje))
            while valor <= 0:
                valor = int(input("Error. Ingrese un numero positivo: "))
            return valor
        except Exception:
            print("Error, solo se admiten número entero.")


def validar_decimales(mensaje):
    """Solicita y valida un número decimal positivo."""
    while True:
        try:
            valor = float(input(mensaje))
            while valor <= 0:
                valor = float(input("Error. Ingrese un numero positivo real: "))
            return valor
        except Exception:
            print("Error, solo se admiten números decimales.")


def validar_texto(mensaje, cantidad_minima, cantidad_maxima):
    """Solicita y valida un texto dentro del rango de caracteres indicado."""
    entrada = input(mensaje)
    caracteres = len(entrada.strip())
    while caracteres < cantidad_minima or caracteres > cantidad_maxima:
        entrada = input("Error, no puede dejar el espacio en blanco: ")
        caracteres = len(entrada.strip())
    return entrada


def validar_menu(mensaje, minimo, maximo):
    """Solicita y valida una opción de menú dentro del rango permitido."""
    op = validar_entero(mensaje)
    while op < minimo or op > maximo:
        op = validar_entero("Error intentelo nuevamente: ")
    return op
