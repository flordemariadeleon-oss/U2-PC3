#FLOR DE MARIA DE LEON MONTES
#Ejercicio 16
print("Si tiene algun problema con su computadora, por favor ")
print("ingrese una opcion del problema que tiene para determinar su problema")
print("1-¿La Computadora enciende?")
print("2-¿Escucha pitidos al encender?")
print("3-¿El monitor muestra una imagen?")
print("0-La computadora funciona bien")
p = int(input("¿Que falla presenta su computadora?"))
if p == 1:
    print("Su computadora tiene una mala conexión eléctrica")
elif p == 2:
    print("Tiene fallo en el hardware")
elif p == 3:
    print("Presenta fallo en el onitor de la tarjeta gráfica")
elif p == 0:
    print("Excelente :D")
else:
    print("La opcion ingresada no es valida")

