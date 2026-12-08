"""
Cajero Automático Simulado
Aprendizaje Autónomo 2 - Lógica de Programación
"""

# ---------- DATOS INICIALES ----------
PIN_CORRECTO = "1234"
MAX_INTENTOS = 3
saldo = 500.00
historial = []  # Lista de movimientos realizados


# ---------- FUNCIONES ----------
def validar_pin():
    """Pide el PIN hasta 3 veces (estructura repetitiva + condicional)."""
    intentos = 0
    while intentos < MAX_INTENTOS:
        pin = input("Ingrese su PIN: ")
        if pin == PIN_CORRECTO:
            print("Acceso concedido.\n")
            return True
        intentos += 1
        print(f"PIN incorrecto. Intentos restantes: {MAX_INTENTOS - intentos}")
    print("Tarjeta bloqueada por exceso de intentos.")
    return False


def leer_monto(mensaje):
    """Lee un monto y valida que sea un número positivo."""
    while True:  # Se repite hasta que el usuario ingrese un valor válido
        try:
            monto = float(input(mensaje))
            if monto > 0:
                return monto
            print("El monto debe ser mayor que cero.")
        except ValueError:
            print("Entrada inválida. Ingrese solo números.")


def consultar_saldo():
    print(f"\nSu saldo actual es: ${saldo:.2f}")


def depositar():
    global saldo
    monto = leer_monto("Monto a depositar: $")
    saldo += monto
    historial.append(f"Depósito: +${monto:.2f}")
    print(f"Depósito exitoso. Nuevo saldo: ${saldo:.2f}")


def retirar():
    global saldo
    monto = leer_monto("Monto a retirar: $")
    # Condicional: verifica que haya fondos suficientes
    if monto > saldo:
        print("Fondos insuficientes.")
    else:
        saldo -= monto
        historial.append(f"Retiro: -${monto:.2f}")
        print(f"Retiro exitoso. Nuevo saldo: ${saldo:.2f}")


def ver_historial():
    print("\n--- Historial de movimientos ---")
    if len(historial) == 0:
        print("Aún no hay movimientos.")
    else:
        # Bucle for para recorrer la lista
        for i, mov in enumerate(historial, start=1):
            print(f"{i}. {mov}")


def mostrar_menu():
    print("\n===== CAJERO AUTOMÁTICO =====")
    print("1. Consultar saldo")
    print("2. Depositar")
    print("3. Retirar")
    print("4. Ver historial")
    print("5. Salir")


# ---------- PROGRAMA PRINCIPAL ----------
def main():
    if not validar_pin():
        return

    opcion = ""
    while opcion != "5":  # El menú se repite hasta elegir "Salir"
        mostrar_menu()
        opcion = input("Elija una opción: ")

        if opcion == "1":
            consultar_saldo()
        elif opcion == "2":
            depositar()
        elif opcion == "3":
            retirar()
        elif opcion == "4":
            ver_historial()
        elif opcion == "5":
            print("Gracias por usar el cajero. ¡Hasta pronto!")
        else:
            print("Opción inválida. Intente de nuevo.")


if __name__ == "__main__":
    main()
