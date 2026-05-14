"""Módulo de conversión de temperaturas entre Celsius, Fahrenheit y Kelvin."""


def parar():
    """Pausa la ejecución hasta que el usuario presione Enter."""
    input("Presione <ENTER> para continuar")


def capturar():
    """Captura una temperatura ingresada por el usuario.

    Returns:
        float: La temperatura ingresada, o None si el valor no es válido.
    """
    try:
        temperatura = float(input("Por favor digite la temperatura: "))
        return temperatura
    except ValueError:
        print("Error: Debe ingresar un número válido.")
        return None


def celsius_fahrenheit(celsius):
    """Convierte una temperatura de Celsius a Fahrenheit.

    Args:
        celsius (float): Temperatura en grados Celsius.

    Returns:
        float: Temperatura equivalente en Fahrenheit.
    """
    return (celsius * 9 / 5) + 32


def celsius_kelvin(celsius):
    """Convierte una temperatura de Celsius a Kelvin.

    Args:
        celsius (float): Temperatura en grados Celsius.

    Returns:
        float: Temperatura equivalente en Kelvin.
    """
    return celsius + 273.15


def kelvin_fahrenheit(kelvin):
    """Convierte una temperatura de Kelvin a Fahrenheit.

    Args:
        kelvin (float): Temperatura en Kelvin.

    Returns:
        float: Temperatura equivalente en Fahrenheit.
    """
    return (kelvin - 273.15) * 9 / 5 + 32


def kelvin_celsius(kelvin):
    """Convierte una temperatura de Kelvin a Celsius.

    Args:
        kelvin (float): Temperatura en Kelvin.

    Returns:
        float: Temperatura equivalente en grados Celsius.
    """
    return kelvin - 273.15


def fahrenheit_kelvin(fahrenheit):
    """Convierte una temperatura de Fahrenheit a Kelvin.

    Args:
        fahrenheit (float): Temperatura en Fahrenheit.

    Returns:
        float: Temperatura equivalente en Kelvin.
    """
    return (fahrenheit - 32) * 5 / 9 + 273.15


def fahrenheit_celsius(fahrenheit):
    """Convierte una temperatura de Fahrenheit a Celsius.

    Args:
        fahrenheit (float): Temperatura en Fahrenheit.

    Returns:
        float: Temperatura equivalente en grados Celsius.
    """
    return (fahrenheit - 32) * 5 / 9


def mostrar_menu():
    """Muestra el menú principal y retorna la opción elegida por el usuario.

    Returns:
        str: La opción seleccionada por el usuario.
    """
    return input(
        "\nSeleccione una opción:\n"
        "1 --> Capturar Temperatura\n"
        "2 --> Celsius a Fahrenheit\n"
        "3 --> Celsius a Kelvin\n"
        "4 --> Kelvin a Fahrenheit\n"
        "5 --> Kelvin a Celsius\n"
        "6 --> Fahrenheit a Kelvin\n"
        "7 --> Fahrenheit a Celsius\n"
        "0 --> Salir\n"
        "Opción: "
    )


def manejar_conversion(opcion, temperatura):
    """Ejecuta la conversión correspondiente según la opción seleccionada.

    Args:
        opcion (str): La opción elegida por el usuario.
        temperatura (float | None): La temperatura previamente capturada.
    """
    if temperatura is None:
        print("Primero debe capturar una temperatura.")
        esperar_confirmacion()
        return

    conversiones = {
        "2": (celsius_fahrenheit, "{t} °C = {r:.2f} °F"),
        "3": (celsius_kelvin,     "{t} °C = {r:.2f} K"),
        "4": (kelvin_fahrenheit,  "{t} K  = {r:.2f} °F"),
        "5": (kelvin_celsius,     "{t} K  = {r:.2f} °C"),
        "6": (fahrenheit_kelvin,  "{t} °F = {r:.2f} K"),
        "7": (fahrenheit_celsius, "{t} °F = {r:.2f} °C"),
    }

    funcion, plantilla = conversiones[opcion]
    resultado = funcion(temperatura)
    print(plantilla.format(t=temperatura, r=resultado))
    esperar_confirmacion()


def main():
    """Función principal del programa de conversión de temperaturas."""
    continuar = True
    temperatura = None

    while continuar:
        opcion = mostrar_menu()

        if opcion == "1":
            temperatura = capturar()
        elif opcion in ("2", "3", "4", "5", "6", "7"):
            manejar_conversion(opcion, temperatura)
        elif opcion == "0":
            print("Bye")
            continuar = False
        else:
            print("Seleccione una opción válida.")


if __name__ == "__main__":
    main()