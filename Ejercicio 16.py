# Ejercicio 16
# Una empresa les paga a sus empleados con base en las horas trabajadas en la semana.
# Realice un algoritmo para determinar el sueldo semanal de N trabajadores y, además,
# calcule cuánto pagó la empresa por los N empleados.

n_trabajadores = int(input("Cuantos trabajadores trabajaron: "))
total_empresa = 0
for i in range(1, n_trabajadores + 1):
    n_horas = int(input("Introduce las horas que has trabajado esta semana: "))
    sueldo_x_horas = int(input("Introduce el dinero/hora: "))
    sueldo = sueldo_x_horas * n_horas
    print("Sueldo semanal del trabajador: ", sueldo)
    total_empresa = total_empresa + sueldo
print("La empresa pagó en total: ", total_empresa)