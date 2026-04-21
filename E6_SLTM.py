# Condicionales de Python
# E6_SLTM

#El programa debe preguntar al usuario: 
# Si la computadora enciende. 
# Si escucha pitidos al encender. 
# Si el monitor muestra imagen. 
#Con base en las respuestas, debe diagnosticar: 
# Fallo en conexión eléctrica. 
# Fallo de hardware. 
# Fallo en monitor o tarjeta gráfica. 
# O indicar que la computadora funciona bien.

# Solicitud de datos

# Preguntar al usuario si enciende la computadora
# SLTM
com_encendido = bool(input("¿La computadora enciende? Si(true) No(False): "))


# Preguntar al usuario si escucha pitidos al encender
# SLTM
com_pitido = bool(input("¿Usted escucha pitidos a la hora de encender? Si(True) No(False): "))

# Preguntar al usuario si el monitor muestra imagen
# SLTM
com_monitor = bool(input("¿El monitor muestra la imagen? Si(True) No(False): "))

# Evaluar los posibles casos
if com_encendido == False:
    print("Diagnostico: Verificar conexiones electricas o fuente de poder!")
else:
    # Evaluar pitidos al encender
    if com_pitido == True:
        print("Diagnostico: Problema de hardware (memoria RAM, tarjeta madre)")
    else:
        # Evaluar si hay imagem en el monitor
        if com_encendido == False: 
            print("Diagnostico: Revisar conexiones del monitor o de tarjeta de video")
        else: 
            print ("Diagnostico: La computadora parece que enciende correctamente")