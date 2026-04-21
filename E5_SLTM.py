# Condicionales de Python
# E5_SLTM
# Escenario: En una cafetería, el cliente elige: 
# Opción 1: Café 
# Opción 1: Te
# Opción 3: Chocolate caliente 
# Cualquier otra opción: "Opción no válida"
print("---- Menu ----")
print("Elija su opcion: ")
print("Opción 1: Café ")
print("Opción 2: Te ")
print("Opción 3: Chocolate caliente")

# Solicitud de opcion al usuario
opcion = int(input("Ingrese el numero de la opcion que desee: "))

# Posibles opciones 
if opcion == 1: 
    print("Ha elegido cafe!")
elif opcion == 2: 
    print("Ha elegido te!")
elif opcion == 3: 
    print("Ha elegido chocolate caliente!")
else:
    print("Opcion no valida D:")