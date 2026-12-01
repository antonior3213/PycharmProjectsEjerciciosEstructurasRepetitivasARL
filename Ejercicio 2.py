# Ejercicio 2
# Crea una aplicación que permita adivinar un número. La aplicación genera un número
# aleatorio del 1 al 100. A continuación, va pidiendo números y va respondiendo si el
# número a adivinar es mayor o menor que el introducido, además de los intentos que te
# quedan (tienes 10 intentos para acertarlo). El programa termina cuando se acierta el
# número (además te dice en cuantos intentos lo has acertado), si se llega al límite de
# intentos te muestra el número que había generado.

import random

numero = random.randint(1, 100)
intentos = 0

while intentos < 10:
    n = int(input("Número: "))
    intentos = intentos + 1
    if n == numero:
        print("Acertaste en", intentos, "intentos")
        break
    if numero > n:
        print("El número es mayor")
    else:
        print("El número es menor")
    print("Te quedan", 10 - intentos, "intentos")

if n != numero:
    print("Perdiste. El número era", numero)