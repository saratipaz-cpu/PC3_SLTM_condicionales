# Condicionales de Python
# E1_SLTM

# Ejercicio No.1
#  Sistema de clasificación de temperatura
# Escenario: Un termómetro digital muestra la temperatura actual. Según la temperatura, el sistema debe indicar:
# 1. Más de 35°C → "Alerta: Calor extremo"
# 2. Entre 26°C y 35°C → "Hace calor" 
# 3. Entre 16°C y 25°C → "Clima agradable"
# 4. Entre 6°C y 15°C → "Hace frío" 
# 5. 5°C o menos → "Alerta: Frío extremo"

# Solicitar dato de temperatura al usuario
temperatura = float(input("Ingrese la temperatura actual: "))

if temperatura <= 5:
    print("Alerta: Frio extremo!") # <--  5°C o meno
elif temperatura >= 6 and temperatura <= 15:
    print("Hace frio!") # <-- Entre 6°C y 15°C 
elif temperatura >=16 and temperatura <= 25:
    print("Clima agradable!") # <--  Entre 16°C y 25°C
elif temperatura >= 26 and temperatura <= 35:
    print("Hace calor!") # <-- Entre 26°C y 35°C
elif temperatura > 35:
    print("Alerta: Calor Extremo!") # <--  Más de 35°C
