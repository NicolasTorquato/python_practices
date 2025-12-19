# "Make a program that asks for volume of a cube, then prints:
# Side length
# Face diagonal
# Space diagonal
# Inscribed sphere surface area
# Circumscribed sphere volume"
import math

cube_volume = float(input("Type the volume of your cube: "))

side_lenght = pow(cube_volume, 1/3)

face_diagonal = side_lenght*math.sqrt(2)

space_diagonal = side_lenght*math.sqrt(3)

radius = side_lenght / 2

sphere_surface_area = 4*math.pi*pow(radius, 2)

sphere_volume = (4/3)*math.pi*pow(radius, 3)

print(f"Side length: {round(side_lenght, 2)}")
print(f"Face diagonal: {round(face_diagonal, 2)}")
print(f"Space diagonal: {round(space_diagonal, 2)}")
print(f"Sphere surface area: {round(sphere_surface_area, 2)}")
print(f"Shere volume: {round(sphere_volume, 2)}")