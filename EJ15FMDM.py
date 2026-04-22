#FLOR DE MARIA DE LEON MONTES
#Ejercicio 15
pregunta=input("Desea su pizza vegetariana (SI/NO): ")
if pregunta.upper()=="SI":
    print("Los ingredientes disponibles son:1)Pimenton 2)Tofu ")
ingrediente=input("Ingre el numero del ingrediente que desee (1 o 2): ")
if ingrediente=="1":
    print("Su pizza es vegetaria esta elaborada con: Mozzarella,tomate y Pimenton")
elif ingrediente=="2":
    print("Su pizza es vegetarina esta elaborada con: Mozzarella,tomate y tofu")
else:
    print("Los ingredientes disponibles son:1)Peperoni 2)Jamon 3)Salmon")
ingrediente=input("Ingre el numero del ingrediente que desee (1 o 2 o 3): ")
if ingrediente=="1":
    print("Su pizza no es vegetaria Esta elaborada con: Mozzarella,tomate y Peperoni")
elif ingrediente=="2":
    print("Su pizza no es vegetaria Esta elaborada con: Mozzarella,tomate y Jamon")
else:
    print("Su pizza es vegetarina Esta elaborada con: Mozzarella,tomate y Salmon")

