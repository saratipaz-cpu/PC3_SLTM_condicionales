# Condicionales de Python
# E3_SLTM

# Escenario: Un supermercado ofrece descuentos según el monto de compra: 
# Más de Q500 → 20% de descuento 
# De Q300 a Q500 → 15% de descuento 
# De Q100 a Q299 → 10% de descuento 
# Menos de Q100 → No hay descuento 

# Solicitud de monto de compra
# SLTM
precio = float(input("Ingrese el monto de compra: "))

#Evaluacion de posibles casos
# SLTM
if precio < 0:
    print("Cantidad invalida") # <-- Cantidades negativas
elif precio >= 0 and precio < 100:
    print("No hay descuento D:") # <-- Cantidades de 0 a 99
elif precio >= 100 and precio <= 299:
    print("Recibe un descuento del 10%!, el descuento es de: Q", precio * 0.10)
    print("Su total es: Q", precio - (precio * 0.10)) # <-- Cantidades de 100 a 299
elif precio >= 300 and precio <= 500:
    print("Recibe un descuento del 15%!, el descuento es de: Q", precio * 0.15)
    print("Su total es: Q", precio - (precio * 0.15) ) # <-- Cantidades de 300 a 500
elif precio > 500:
    print("Recibe un descuento del 20%!, el descuento es de: Q", precio * 0.10)
    print(" Su total es: Q", precio - (precio * 0.20)) # <-- Cantidades mayores a 500
 