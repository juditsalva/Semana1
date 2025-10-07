'''UTN Technologies, una reconocida software factory se encuentra en la búsqueda
de ideas para su próximo desarrollo en Python, que promete revolucionar el
mercado.
Las posibles aplicaciones son las siguientes:
● Inteligencia artificial (IA),
● Realidad virtual/aumentada (RV/RA),
● Internet de las cosas (IOT)
Para ello, la empresa realiza entre sus empleados una encuesta, con el
propósito de conocer ciertas métricas.
A) Los datos a ingresar por cada empleado encuestado son:
● nombre del empleado
● edad (no menor a 18)
● género (Masculino - Femenino - Otro)
● tecnologia (IA, RV/RA, IOT)
B) Cargar por terminal 10 encuestas.
C) Determinar:
1. Cantidad de empleados de género masculino que votaron por IOT o IA,
cuya edad esté entre 25 y 50 años inclusive.
2. Porcentaje de empleados que no votaron por IA, siempre y cuando su
género no sea Femenino o su edad se encuentre entre los 33 y 40.
3. Nombre y tecnología que votó, de los empleados de género masculino con
mayor edad de ese género'''
encuestas = 0
empleados = 0
mayor_masculino = 0
while encuestas < 10:
    nombre = input("Ingrese su nombre: ")
    edad = int(input("Ingrese su edad: "))
    while edad < 18:
        edad = int(input("Debe ser mayor. Ingrese su edad correctamente: "))
    genero = input("Ingrese su genero(Masculino - Femenino - Otro): ")
    while genero != "Masculino" and genero != "Femenino" and genero != "otro":
        genero = input("Error.Ingrese su genero correctamente:" )
    tecnologia = (input("Ingrese la tecnologia deseada:\n 1-(IA)\n 2-(RV/RA)\n 3-IOT: "))
    while tecnologia != "1" and tecnologia != "2" and tecnologia != "3":
        tecnologia = input(" Error. Ingrese la tecnologia correctamente:\n 1-(IA)\n 2-(RV/RA)\n 3-IOT: ")
    match tecnologia:
        case "3"| "1":
            if edad > 25 and edad < 51:
                empleados_uno = empleados + 1
        case "2" | "3":
            if genero != "Femenino" and (edad > 40 or edad < 33):
                empleados_dos = empleados + 1
    if genero =="Masculino":
        edad > mayor_masculino
        mayor_masculino = edad
    encuestas += 1
porcentaje_dos = empleados * 10

print(f"Cantidad de empleados de género masculino que votaron por IOT o IA, cuando cuya edad esté entre 25 y 50 años inclusive: {empleados_uno}\n Porcentaje de empleados que no votaron por IA, siempre y cuando su género no sea Femenino o su edad se encuentre entre los 33 y 40: {porcentaje_dos}\n")
print(f"De empleado masculino {nombre} - {tecnologia} con su edad {mayor_masculino}")