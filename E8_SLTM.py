# Condicionales de Python
# E8_SLTM

# El programa debe: 
# • Pedir una contraseña al usuario. 
# • Evaluar si tiene: 
#  o 12 o más caracteres. 
#  o Al menos un número. 
#  o Al menos una letra mayúscula. 
# • Calificar la contraseña como: 
#  o Fuerte 
#  o Moderada 
#  o Débil

# Solicitar datos
#SLTM
contraseña = input("Ingrese una contraseña para evaluacion: ")

# Calcular la longitud de la contraseña
#SLTM
longitud = len(contraseña)

# Verificar si hay numeros
#SLTM
numeros = any(char.isdigit() for char in contraseña)

# Verificar si hay mayusculas 
#SLTM
mayusculas = any(char.isupper() for char in contraseña)

# Evualuar los posibles casos
#SLTM
if longitud >= 12 and numeros and contraseña:
    print("Contraseña fuerte!")
elif  longitud >= 8 and (numeros or mayusculas):
    print("Contraseña moderada. Recomendado mejorar!")
else:
    print("Contraseña debil. Cambiar inmediatamente")

# Mostrar detalles
print("Logitud: ", longitud)
print("¿Numeros? ", numeros)
print("¿Mayusculas? ", mayusculas)

