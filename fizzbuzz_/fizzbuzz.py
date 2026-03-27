#Recorre el numero del 1 a 50 
#Si el numero es divisible por 3, imprime "Fizz"
#Si el numero es divisible por 5, imprime "Buzz"
#Si el numero es divisible por 3 y 5, imprime "FizzBuzz"
#Si el numero no es divisible por 3 ni 5, imprime el numero

for i in range(1, 51):
    if i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    elif i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    else:
        print(i)
        