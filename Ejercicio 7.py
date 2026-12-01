# Ejercicio 7
# Realizar un algoritmo que muestre la tabla de multiplicar de un número introducido por
# teclado.

numero = int(input("Introduce un número: "))

for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")