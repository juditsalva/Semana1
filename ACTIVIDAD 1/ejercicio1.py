'''CLASE 1
Ejercicio 1:
Pedir el nombre y el sueldo, incrementarle un 10% e informar el aumento de su
sueldo para esa persona.'''

nombre = input("Ingrese su nombre: ")
sueldo = float(input("Ingrese su sueldo: "))
sueldo_incrementado = sueldo * 0.10
print(f"A su sueldo {nombre} recibira un aumento de {sueldo_incrementado} pesos")

'''Ejercicio 2:
Pedir una edad. Informar si la persona es mayor de edad (más de 18 años),
adolescente (entre 13 y 17 años) o niño (menor a 13 años).'''
edad = int(input("Me podrias decir tu edad: "))
if edad < 0:
    print("Edad no valida")
elif edad < 13:
    print("Niño")
else:
    if edad > 18 :
        print("Es mayor de edad")
    else:
        print("Es adolescente")

'''Ejercicio 3:
Ingresar 5 números enteros, distintos de cero.
Informar:
a. Cantidad de pares e impares.
b. El menor número ingresado.
c. De los pares el mayor número ingresado.
d. Suma de los positivos.
e. Producto de los negativos.'''

contador_numeros = 0
contador_pares = 0
contador_impares = 0
min_numero = 0
max_pares = 0
suma_positivos = 0
producto_negativos = 1


while contador_numeros < 5:
    numero_enteros = int(input("Ingrese numeros: "))
    if numero_enteros == 0:
        print("Numero no valido")
    else: 
        if numero_enteros % 2 == 0:
            contador_pares += 1
            if max_pares < numero_enteros:
                max_pares = numero_enteros
        else:
            contador_impares += 1
        if min_numero > numero_enteros or contador_numeros == 0:
            min_numero = numero_enteros
        if numero_enteros > 0:
            suma_positivos += numero_enteros
        else:
            producto_negativos *= numero_enteros
        contador_numeros += 1
if producto_negativos == 1:
    producto_negativos = 0
print (f"cantidad de pares: {contador_pares}\n Cantidad de impares: {contador_impares}\n El menor numero es: {min_numero}\n El mayor de los pares : {max_pares}\n La suma de postivos es: {suma_positivos}\n El producto de los negativos: {producto_negativos}")

'''Ejercicio 4:
Pedir una edad y un estado civil, si la edad es menor a 18 años y el estado civil
distinto a "Soltero", mostrar el siguiente mensaje: 'Es muy pequeño para NO ser soltero.'''
edad = int(input("Ingrese edad: "))
estado_civil = input("Ingrese estado civil (Soltero-Casado-Divorciado-Viudo): ")
if edad < 18 and estado_civil != "Soltero":
    print("Es muy pequeño para no ser soltero")

'''Ejercicio 5:
Una agencia de viajes debe sacar las tarifas de los viajes , se cobra $15.000
por cada estadía como base, se pide el ingreso de una estación del
año(Invierno/Verano/Otoño/Primavera) y localidad(Bariloche/Cataratas/Mar del
Plata/Córdoba) para vacacionar para poder calcular el precio final:
-en Invierno: Bariloche tiene un aumento del 20% Cataratas y Córdoba tiene un
descuento del 10% Mar del Plata tiene un descuento del 20%
-en Verano: Bariloche tiene un descuento del 20% Cataratas y Córdoba tiene
un aumento del 10% Mar del Plata tiene un aumento del 20%
-en Otoño y Primavera: Bariloche tiene un aumento del 10% Cataratas tiene un
aumento del 10% Mar del Plata tiene un aumento del 10% y Córdoba tiene el
precio sin descuento.
Validar el ingreso de datos'''

precio = 15000
estacion = input("Ingrese estacion de viaje: (Invierno/Verano/Otoño/Primavera)")
while estacion != "Invierno" and estacion != "Verano" and estacion !="Primavera" and estacion != "Otoño":
    estacion = input("Error. ingrese la estacion correctamente: ")

localidad = input("Ingrese la localidad de viaje(Bariloche/Cataratas/Mar del Plata/Córdoba)")
while localidad != "Bariloche" and localidad != "Mar del plata" and localidad !="Cordoba" and localidad != "Cataratas":
    localidad = input("Error. Ingrese la localidad correctamente: ")

match estacion:
    case "Invierno":
        match localidad:
            case "Bariloche":
                aumento_descuento = 1.20
            case "Mar del plata":
                aumento_descuento = 0.80
            case _:
                aumento_descuento = 0.90
    case "Verano":
        match localidad:
            case "Bariloche":
                aumento_descuento = 0.80
            case "Mar del plata":
                aumento_descuento = 1.20
            case _:
                aumento_descuento = 1.10
    case _:
        match localidad :
            case "Cordoba":
                precio_final = precio
            case _:
                aumento_descuento =  1.10
precio_final = precio * aumento_descuento
print(f"Su precio final de viaje es: {precio_final} pesos")
