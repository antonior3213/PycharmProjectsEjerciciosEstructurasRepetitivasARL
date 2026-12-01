# Ejercicio 17
# Una empresa les paga a sus empleados con base en las horas trabajadas en la semana.
# Para esto, se registran los días que trabajó y las horas de cada día. Realice un
# algoritmo para determinar el sueldo semanal de N trabajadores y además calcule cuánto
# pagó la empresa por los N empleados.

n_trabajadores = int(input("Ingrese la cantidad de trabajadores: "))
total_empresa = 0
for i in range(1, n_trabajadores + 1):
    horas_semana = 0
    n_dias = int(input("¿Cuántos días trabajó? "))
    pago_hora = float(input("Ingrese el pago hora del trabajador: "))
    for j in range(1, n_dias + 1):
        horas_dia = float(input("Ingrese las horas del trabajador: "))
        horas_semana = horas_semana + horas_dia
    sueldo = pago_hora * horas_semana
    print("Sueldo semanal del trabajador: ", sueldo)
    total_empresa = total_empresa + sueldo
print("La empresa pagó en total: ", total_empresa)