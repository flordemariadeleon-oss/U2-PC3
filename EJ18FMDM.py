#FLOR DE MARIA DE LEON MONTES
#Ejercicio 18
contraseña = input("Introduce una contraseña para evaluacion: ")
longitud = len(contraseña)
contiene_numero = any(char.isdigit() for char in contraseña)
contiene_mayusculas = any(char.isupper() for char in contraseña)

if longitud >= 12 and contiene_numero and contiene_mayusculas:
    print("Contraseña fuerte.")
elif longitud >= 8 and (contiene_numero or contiene_mayusculas):
    print("Contraseña moderada. Recomendado mejorar.")
else:
    print ("Contraseña débil. Cambiar inmediatamente.")
    print("Longitud de la contraseña:", longitud)
    print("¿Contiene números ?: ", contiene_numero)
    print("¿Contiene mayusculas? : ", contiene_mayusculas)
