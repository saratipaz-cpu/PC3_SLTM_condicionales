# Condicionales de Python
# E2_SLTM

# Evaluación de resultados de una competencia
# Escenario: En una carrera de atletismo: 
# Primer lugar → "¡Felicidades, ganaste la medalla de oro!" 
# Segundo lugar → "¡Bien hecho! Medalla de plata." 
# Tercer lugar → "¡Buen esfuerzo! Medalla de bronce." 
# Cualquier otra posición → "Gracias por participar."

# Solicitar posicion al usuario
posicion = int(input("Indique la posicion que obtuvo en la carrera de atletismo: "))

# Evaluacion de los posibles casos
if posicion == 1:
    print("Primer lugar, ¡Felicidades, ganaste la medalla de oro!") # <-- Primer lugar
elif posicion == 2: 
    print("Segundo lugar, ¡Bien hecho! Medalla de plata") # <-- Segundo lugar
elif posicion == 3: 
    print("Tercer lugar, ¡Buen esfuerzo! Medalla de bronce") # <-- Tercer lugar
else: 
    print("Gracias por participar! :D") # <-- Cuarto lugar para abajo