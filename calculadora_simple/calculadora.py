print("Calculadora Simple")
print("1. Suma")
print("2. Resta")
print("3. Multiplicacion")
print("4. Division")
print("5. Salir")

def suma():
    num1 = float(input("Ingrese el primer numero: "))
    num2 = float(input("Ingrese el segundo numero: "))
    print(f"La suma de {num1} y {num2} es {num1 + num2}")

def resta():
    num1 = float(input("Ingrese el primer numero: "))
    num2 = float(input("Ingrese el segundo numero: "))
    print(f"La resta de {num1} y {num2} es {num1 - num2}")

def multiplicacion():
    num1 = float(input("Ingrese el primer numero: "))
    num2 = float(input("Ingrese el segundo numero: "))
    print(f"La multiplicacion de {num1} y {num2} es {num1 * num2}")

def division():
    num1 = float(input("Ingrese el primer numero: "))
    while True:
        num2 = float(input("Ingrese el segundo numero: "))
        if num2 == 0:
            print("Error: No se puede dividir por 0. Por favor ingrese un numero distinto de 0.")
        else:
            print(f"La division de {num1} y {num2} es {num1 / num2}")
            break

opciones = {
    1: suma,
    2: resta,
    3: multiplicacion,
    4: division
}

while True:
    try:
        opcion = int(input("Ingrese una opcion: "))
    except ValueError:
        print("Por favor, ingrese una opcion valida (numero entero).")
        continue

    if opcion == 5:
        print("Gracias por usar la calculadora")
        break
    accion = opciones.get(opcion)
    if accion:
        accion()
    else:
        print("Opcion no valida")
