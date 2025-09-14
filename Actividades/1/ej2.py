import math

suma = 0
x = float(input("Ingrese valor de x: "))
suma = suma + x
y = float(input("Ingrese valor de y: "))
x = x + math.pow(y, 2)
suma = suma + x/y
print(f"El valor de la suma es: {suma}")
