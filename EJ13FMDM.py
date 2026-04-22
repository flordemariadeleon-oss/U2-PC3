#FLOR DE MARIA DE LEON MONTES
#Ejercicio 13
puntuacion = float(input("Introduce tu puntuacion (0.0, 0.4, 0.6 o más): "))

if puntuacion == 0.0:
    print("Tu nivel de rendimiento es Inaceptable")
elif puntuacion == 0.4:
    print("Tu nivel de rendimiento es Aceptable")
else:
    print("Tu nivel de rendimiento es Meritorio")
puntuacion = 0.6
dinero_recibido = 2400 * puntuacion
print(f"Tu dinero total recibido es de:",dinero_recibido)
