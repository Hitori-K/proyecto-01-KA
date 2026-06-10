# Conversor de Unidades
print("\n============== conversor de unidades v0.1 alpha ======================")

# listas para almacenar las conversiones realizadas
temperatura_c_f = []
temperatura_f_c = []
distancia_m_km = []
distancia_km_m = []
peso_lb_kg = []
peso_kg_lb = []

# funciones para realizar las conversiones

def solicitar_float(prompt):
    while True:
        valor = input(prompt)
        try:
            return float(valor)
        except ValueError:
            print("Entrada no válida. Ingrese un número válido.")

def convertir_temperatura_c_f():
    celcius = solicitar_float("Ingrese la temperatura en Celsius: ")
    fahrenheit = (celcius * 9/5) + 32
    print(f"La temperatura en Fahrenheit es: {fahrenheit}")


def convertir_temperatura_f_c():
    fahrenheit = solicitar_float("Ingrese la temperatura en Fahrenheit: ")
    celcius = (fahrenheit - 32) * 5/9
    print(f"La temperatura en Celsius es: {celcius}")


def convertir_distancia_m_km():
    metros = solicitar_float("Ingrese la distancia en metros: ")
    kilometros = metros / 1000
    print(f"La distancia en kilómetros es: {kilometros}")


def convertir_distancia_km_m():
    kilometros = solicitar_float("Ingrese la distancia en kilómetros: ")
    metros = kilometros * 1000
    print(f"La distancia en metros es: {metros}")


def convertir_peso_kg_lb():
    kilogramos = solicitar_float("Ingrese el peso en kilogramos: ")
    libras = kilogramos * 2.20462
    print(f"El peso en libras es: {libras}")


def convertir_peso_lb_kg():
    libras = solicitar_float("Ingrese el peso en libras: ")
    kilogramos = libras / 2.20462
    print(f"El peso en kilogramos es: {kilogramos}")


def mostrar_menu():
    print("\nBienvenido al conversor de unidades, por favor seleccione la categoría que desea convertir:")
    print("1. Temperatura")
    print("2. Distancia")
    print("3. Peso")
    print("4. Salir")


while True:
    mostrar_menu()
    try:
        opcion = int(input("Ingrese el número de la categoría: "))
    except ValueError:
        print("Opción no válida, por favor seleccione una opción válida.")
        continue

    match opcion:
        case 1:
            while True:
                print("\nSeleccione la conversión de temperatura:")
                print("1. Celsius a Fahrenheit")
                print("2. Fahrenheit a Celsius")
                try:
                    opcion_temperatura = int(input("Ingrese el número de la conversión: "))
                except ValueError:
                    print("Opción no válida. Intente nuevamente.")
                    continue

                match opcion_temperatura:
                    case 1:
                        convertir_temperatura_c_f()
                        break
                    case 2:
                        convertir_temperatura_f_c()
                        break
                    case _:
                        print("Opción no válida. Intente nuevamente.")

        case 2:
            while True:
                print("\nSeleccione la conversión de distancia:")
                print("1. Metros a Kilómetros")
                print("2. Kilómetros a Metros")
                try:
                    opcion_distancia = int(input("Ingrese el número de la conversión: "))
                except ValueError:
                    print("Opción no válida. Intente nuevamente.")
                    continue

                match opcion_distancia:
                    case 1:
                        convertir_distancia_m_km()
                        break
                    case 2:
                        convertir_distancia_km_m()
                        break
                    case _:
                        print("Opción no válida. Intente nuevamente.")

        case 3:
            while True:
                print("\nSeleccione la conversión de peso:")
                print("1. Kilogramos a Libras")
                print("2. Libras a Kilogramos")
                try:
                    opcion_peso = int(input("Ingrese el número de la conversión: "))
                except ValueError:
                    print("Opción no válida. Intente nuevamente.")
                    continue

                match opcion_peso:
                    case 1:
                        convertir_peso_kg_lb()
                        break
                    case 2:
                        convertir_peso_lb_kg()
                        break
                    case _:
                        print("Opción no válida. Intente nuevamente.")

        case 4:
            print("Gracias por usar el conversor de unidades. ¡Hasta luego!")
            break
        case _:
            print("Opción no válida, por favor seleccione una opción válida.")

    if opcion == 4:
        break

    print("\nVolviendo al menú principal...\n")
