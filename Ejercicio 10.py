# Ejercicio 10
# Algoritmo que muestre la tabla de multiplicar de los números 1,2,3,4 y 5.

#da la tablas de multiplicar del 1 al 5 d
numero = 1
while numero <= 5:
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")
    numero = numero + 1