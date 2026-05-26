def pedir_numero_positivo(mensaje, minimo=1, maximo=None):
    """Pide un número entero positivo, rechaza letras y negativos."""
    while True:
        entrada = input(mensaje).strip()
        if not entrada.lstrip("-").isdigit():
            print("Error: este campo solo acepta números. Intente de nuevo.")
            continue
        valor = int(entrada)
        if valor < minimo:
            print(f"Error: el número debe ser positivo (mínimo {minimo}). Intente de nuevo.")
        elif maximo is not None and valor > maximo:
            print(f"Error: el número debe ser como máximo {maximo}. Intente de nuevo.")
        else:
            return valor

def pedir_texto(mensaje):
    """Pide un nombre, rechaza campos vacíos y entradas con números."""
    while True:
        valor = input(mensaje).strip()
        if valor == "":
            print("Error: este campo no puede estar vacío. Intente de nuevo.")
        elif any(c.isdigit() for c in valor):
            print("Error: este campo no acepta números, solo letras. Intente de nuevo.")
        else:
            return valor

def pedir_documento(mensaje):
    """Pide un documento, rechaza campos vacíos y entradas con letras."""
    while True:
        valor = input(mensaje).strip()
        if valor == "":
            print("Error: este campo no puede estar vacío. Intente de nuevo.")
        elif not valor.isdigit():
            print("Error: el documento solo acepta números. Intente de nuevo.")
        else:
            return valor
