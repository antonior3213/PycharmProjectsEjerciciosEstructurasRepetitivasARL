# Ejercicio 1
# Crea una aplicación que pida un número y calcule su factorial (El factorial de un
# número es el producto de todos los enteros entre 1 y el propio número y se representa
# por el número seguido de un signo de exclamación. Por ejemplo, 5! = 1x2x3x4x5=120),

n = int(input("Número: "))
while n < 0:
    n = int(input("Introduce un entero no negativo: "))
factorial = 1
i = 1
while i <= n:
    factorial = factorial * i
    i = i + 1
print(factorial)