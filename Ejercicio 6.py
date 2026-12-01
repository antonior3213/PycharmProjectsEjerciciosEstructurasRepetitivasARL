# Ejercicio 6
# Escribir un programa que imprima todos los números pares entre dos números que se le
# pidan al usuario.

n = int(input("Ingrese un numero: "))
n2 = int(input("Ingrese otro numero: "))
n, n2 = sorted((n, n2))
for i in range(n, n2 + 1):
    if i % 2 == 0:
        print(i)