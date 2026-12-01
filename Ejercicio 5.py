# Ejercicio 5
# Algoritmo que pida caracteres e imprima ‘VOCAL’ si son vocales y ‘NO VOCAL’ en caso
# contrario, el programa termina cuando se introduce un espacio.

while True:
    caracter = input("Introduce un carácter (espacio para salir): ")
    if caracter == " ":
        break
    if len(caracter) != 1:
        print("Introduce un solo carácter.")
        continue
    if caracter.lower() in "aeiouáéíóúü":
        print("VOCAL")
    else:
        print("NO VOCAL")
