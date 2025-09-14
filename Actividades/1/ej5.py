import math

radio = float(input("Digite el radio del circulo: "))
area = math.pi*(math.pow(radio, 2))
longitud = 2*math.pi*radio
print(f"El radio es: {radio}")
print(f"El area es: {area}")
print(f"La longitud de la circunferencia es: {longitud}")
