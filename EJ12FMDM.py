#FLOR DE MARIA DE LEON MONTES
#Ejercicio 12
ingreso=float(input("Por favor, ingrese su ingreso mensual ($): "))
if ingreso<1000:
    print("Su tasa tributaria es del 5%")
elif 1000<=ingreso <=2000:
    print("Su tasa tributaria es de 15%")
elif 2000<ingreso<=3500:
    print("Su tasa tributaria es de 20%")
elif 3500<=ingreso<=6000:
    print("Su tasa tributaria es de 30%")
elif ingreso >=6000:
    print("Su tasa tributaria es 45%")

