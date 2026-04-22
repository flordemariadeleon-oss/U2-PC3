#FLOR DE MARIA DE LEON MONTES
#Ejercicio 11
n = input("Dime tu nombre: ")
s = input("Dime tu sexo (m/f): ")
d = "abcdefghijklmnopqrstuvwxyz"
if s == "m" and n[0].lower() in d[:15]:
 print("Por ser hombre pertecenes al grupo A")
elif s == "f" and n[0].lower() in d[:14]:
 print("Por ser mujer pertecenes al grupo A")
elif s == "m" and n[0].lower() in d[15:]:
 print("Por ser hombre pertecenes al grupo B")
elif s == "f" and n[0].lower() in d[14:]:
 print("Por ser mujer pertecenes al grupo B")
