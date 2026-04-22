#FLOR DE MARIA DE LEON MONTES
#Ejercicio 3
total = int(input("Ingrese el total de su compra para determianr su decuento: "))
if total >= 500:
    descuento = total * 0.20
elif total >=300:
    descuento = total * 0.15
elif total >= 100:
    descuento = total * 0.10
else:
    descuento = 0

total_pagar = total - descuento

print("Total antes del descuento: Q", total)
print("Descuento aplicado: Q", descuento)
print("Total a pagar: Q", total_pagar)
