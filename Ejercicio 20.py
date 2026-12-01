#Mostrar en pantalla los N primero número primos. Se pide por teclado la cantidad de números primos que queremos mostrar

cont = 0
num = 2

while cont < n:
    es_primo = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            es_primo = False
            break
    if es_primo:
        print(num)
        cont += 1
    num += 1
n = int(input("Cantidad de primos: "))

cont = 0
num = 2

while cont < n:
    es_primo = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            es_primo = False
            break
    if es_primo:
        print(num)
        cont += 1
    num += 1