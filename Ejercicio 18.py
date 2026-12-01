# Ejercicio 18
# Hacer un programa que muestre un cronometro, indicando las horas, minutos y segundos.

from time import monotonic, sleep

inicio = monotonic()
segundo_anterior = -1

try:
    while True:
        transcurrido = monotonic() - inicio
        segundos_totales = int(transcurrido)
        if segundos_totales != segundo_anterior:
            horas, resto = divmod(segundos_totales, 3600)
            minutos, segundos = divmod(resto, 60)
            print(f"\r{horas:02d}:{minutos:02d}:{segundos:02d}", end="", flush=True)
            segundo_anterior = segundos_totales
        sleep(segundos_totales + 1 - transcurrido)
except KeyboardInterrupt:
    print()
