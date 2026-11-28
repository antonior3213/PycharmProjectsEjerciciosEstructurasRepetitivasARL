pago_mensual = 10
total_pagado = 0
for i in range(1, 21):
    print("Págaras mensualmente: ", pago_mensual)
    total_pagado = total_pagado + pago_mensual
    pago_mensual = pago_mensual * 2
print("El total de lo que has pagado es: ", total_pagado)