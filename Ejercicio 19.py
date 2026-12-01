# Ejercicio 19
# Realizar un ejemplo de menú, donde podemos escoger las distintas opciones hasta que
# seleccionamos la opción de “Salir”.

#Realizar un ejemplo de menú, donde podemos escoger las distintas opciones hasta que seleccionamos la opción de “Salir”.
boton1 = "Avanzar"
boton2 = "Parar"
boton3 = "Salir"

eleccion = 0
while eleccion != 3:
    print("Elija una opcion valida")
    print("1", boton1, "2", boton2, "3", boton3)
    eleccion = int(input("Elije una opcion: "))
    if eleccion == 1:
        print("Has elegido", boton1)
    elif eleccion == 2:
        print("Has elegido", boton2)
    elif eleccion == 3:
        print("Saliendo...")
    else:
        print("Opcion no valida")