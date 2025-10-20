# def pedir_entero():
#     numero = int(input("Ingrese un número entero: "))
#     return numero

# print(pedir_entero())

#2
# def pedir_flotante () -> float: 
#     flotante = float(input("ingrese un flotante: "))
#     return flotante

# print (pedir_flotante())
#3
# def ingresar_cadena () -> str:
#     cadena = str(input("ingrese una cadena: "))
#     return cadena 

# print(ingresar_cadena())

#4
# base = int(input("Ingrese una base: "))
# altura = int(input("Ingrese una altura: "))

# def area_rectangulo(base, altura):
#     area = base * altura
#     return area

# print(area_rectangulo(base, altura))

#5
# import math

# def area_circulo():
#     radio = float(input("Ingrese el radio del círculo: "))
#     area = math.pi * (radio ** 2)
#     return area

# print("El área del círculo es:", area_circulo())

#6
# def numero_par () -> str:
#     numero = int(input("ingrese un numero: "))
#     if numero % 2 == 0:
#         print ("el numero es par:")
#     else:
#         print ("el numero es impar")
#     return numero

# print (numero_par())

#7
# def numero_par() -> True|False:
#     numero = int(input("ingrese un numero: "))
#     if numero % 2 == 0:
#         print(True)
#     else:
#         print(False)
#     return numero

# print (numero_par())

#8 
# def encontrar_max ():
#     numero_a = int(input("ingrese un numero: "))
#     numero_b = int(input("ingrese un numero: "))
#     numero_c = int(input("ingrese un numero: "))
#     maximo = numero_a
#     if numero_b > maximo:
#         maximo = numero_b
#     if numero_c > maximo:
#         maximo = numero_c
#     return maximo 
    
# print ("el maximo es: ",encontrar_max())

#9
# def calcular_potencia ():
#     base = int(input("ingrese la base:"))
#     exponente = int(input("ingrese un exponente: "))
#     potencia = base * exponente 
#     return potencia 

# print (calcular_potencia())

#10
# def calcular_primo ()-> True|False:
#     numero_primo = int(input("ingrese un numero: "))
#     if numero_primo % numero_primo == 1 and numero_primo % 1 == numero_primo:
#         print(True)
#     else:
#         print(False)
#     return numero_primo

# print (calcular_primo)

#12 
# def tabla_multiplicar(inicio=1, fin=10):
#     numero = int(input("Ingrese un número: "))
#     for i in range(inicio, fin + 1):
#         print(f"{numero} x {i} = {numero * i}")

# tabla_multiplicar()

from funciones import * 
