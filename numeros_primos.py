try:
    numero = int(input("Ingrese un numero: "))
    if numero < 2:
        print("El numero no es primo")
    else:
        for i in range(2, int(numero ** 0.5) + 1):
            if numero % i == 0:
                print("El numero no es primo")
                break
        else:
            print("El numero es primo")
except ValueError:
    print("Error: debe ingresar un numero entero valido")