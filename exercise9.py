# "Given the volume of a cube, find the surface area of the largest sphere that fits inside it."
import math

volume_cube = float(input("Type the volume of your cube: "))

side = pow(volume_cube, 1/5)

cube_diagonal = side * math.sqrt(2)

surface_area = 4*math.pi*pow((cube_diagonal/2), 2)

print(f"The surface area of the biggest sphere fitting in your cube is {round(surface_area)}cm²")