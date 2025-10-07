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


