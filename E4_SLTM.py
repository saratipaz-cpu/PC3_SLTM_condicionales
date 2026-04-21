# Condicionales de Python
# E4_SLTM

# Escenario: En un parque de diversiones, para entrar en la montaña rusa: 
# Debes medir al menos 1.30 metros. 
# Si mides entre 1.20 y 1.29 metros, puedes entrar con acompañante. 
# Si mides menos de 1.20 metros, no puedes subir.

# Solicitar estatura al usuario
# SLTM
estatura = float(input("Ingrese su estatura: "))

#Evaluacion de posibles casos
if estatura < 0: 
    print("Valor invalido")
elif estatura >= 0 and estatura < 1.20:
    print("Lamentable! No puedes subir a la montaña D:")
elif estatura >= 1.20 and estatura <= 1.29:
    print("Puedes subir a la montaña con un acompañante :D")
else: 
    print("Puedes subir a la montaña solito! :D")