# Condicionales de Python
# E7_SLTM
# El programa debe: 
# • Pedir los años de experiencia del desarrollador. 
# • Preguntar qué tipo de tecnología prefiere trabajar (backend, frontend, fullstack). 
# • Según la experiencia (senior o junior) y el área, asignar un proyecto adecuado.

#Solicitar datos
#SLTM

# Solicitar años de experiencia 
# SLTM
años_exp = int(input("Ingrese sus años de experiencia como desarrollador: "))

# Solicitar tipo de tecnologia prefiere
# SLTM
tipo_tecno = input("¿Qué tipo de tecnología prefiere trabajar? (backend/fronted/fullstack): ")

# Asignar el area y proyecto adecuado
# SLTM
# Es senior o junior
if años_exp >= 5:
    senior = True
else: 
    senior = False

# Evaluar el tipo de tecnologia y experiencia para el proyecto asignado
if tipo_tecno == "backend" and senior: 
    print("Proyecto: Microservicios")
elif tipo_tecno == "fronted" and senior:
    print("Proyecto: Plataforma de ventas ")
elif tipo_tecno == "fullstack" and senior:
    print("Proyecto: Sistema ERP completo!") # Luego cuando no es senior
if tipo_tecno == "backend" and not senior: 
    print("Proyecto: APIs basicas para e-commerce")
elif tipo_tecno == "fronted" and not senior:
    print("Proyecto: Diseño de landing pages")
elif tipo_tecno == "fullstack" and not senior:
    print("Proyecto: Modulo de autenticacion de usuarios")
else: 
    print("Error: No escribio bien :V")
