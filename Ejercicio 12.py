ahorro_total = 0

for mes in range(1, 13):
    deposito = float(input(f"Depósito del mes {mes}: "))
    ahorro_total += deposito
    print(f"Mes {mes} -> ahorrado: {ahorro_total:.2f} €")

print(f"Ahorro anual: {ahorro_total:.2f} €")