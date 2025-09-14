class Sphere:
    def __init__(self, name, weight):

        self.name = name
        self.weight = weight

class SphereComparator:
    def __init__(self, sphere_a, sphere_b, sphere_c):

        self.sphere_a = sphere_a
        self.sphere_b = sphere_b
        self.sphere_c = sphere_c

    def find_heaviest_sphere(self):

        if self.sphere_a.weight > self.sphere_b.weight and self.sphere_a.weight > self.sphere_c.weight:
            return self.sphere_a.name
        elif self.sphere_b.weight > self.sphere_a.weight and self.sphere_b.weight > self.sphere_c.weight:
            return self.sphere_b.name
        else:
            return self.sphere_c.name

# Ejemplo de uso
name_a = input("Ingrese el nombre de la esfera A: ")
weight_a = float(input("Ingrese el peso de la esfera A: "))

name_b = input("Ingrese el nombre de la esfera B: ")
weight_b = float(input("Ingrese el peso de la esfera B: "))

name_c = input("Ingrese el nombre de la esfera C: ")
weight_c = float(input("Ingrese el peso de la esfera C: "))

sphere_a = Sphere(name_a, weight_a)
sphere_b = Sphere(name_b, weight_b)
sphere_c = Sphere(name_c, weight_c)

comparator = SphereComparator(sphere_a, sphere_b, sphere_c)
heaviest_sphere = comparator.find_heaviest_sphere()
print(f"La esfera más pesada es la esfera {heaviest_sphere}.")
