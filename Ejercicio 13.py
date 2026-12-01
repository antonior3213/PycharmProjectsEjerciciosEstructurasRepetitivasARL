# Ejercicio 13
# Una empresa tiene el registro de las horas que trabaja diariamente un empleado durante
# la semana (seis días) y requiere determinar el total de éstas, así como el sueldo que
# recibirá por las horas trabajadas.

pago_hora = float(input("Pago por hora: "))
horas_totales = 0

for dia in range(1, 7):
    horas_totales += float(input(f"Horas del día {dia}: "))

sueldo = horas_totales * pago_hora
print(f"Total de horas trabajadas: {horas_totales:g}")
print(f"Sueldo: {sueldo:.2f} €")
