# Ejercicio 12
# Realizar un algoritmo para determinar cuánto ahorrará una persona en un año, si al
# final de cada mes deposita cantidades variables de dinero; además, se quiere saber
# cuánto lleva ahorrado cada mes.

ahorro_total = 0

for mes in range(1, 13):
    deposito = float(input(f"Depósito del mes {mes}: "))
    ahorro_total += deposito
    print(f"Mes {mes} -> ahorrado: {ahorro_total:.2f} €")

print(f"Ahorro anual: {ahorro_total:.2f} €")