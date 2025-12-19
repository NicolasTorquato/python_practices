# "Build a program that takes ANY 3D shape volume and tells if a sphere can fit inside."
import math

height = float(input("Type the height of your object: "))
width = float(input("Type the width of your object: "))
depth = float(input("Type the depth of your object: "))

obj_volume = height*width*depth
minimum_side = min(height, width, depth)
sphere_radius = minimum_side / 2
sphere_volume = ((4/3)*math.pi)*pow(sphere_radius, 3)

print(f"The total volume of your object is {round(obj_volume, 2)}")
print(f"The radius of the biggest sphere radius is {round(sphere_radius, 2)}")
print(f"The volume of the biggest sphere that fits inside is {round(sphere_volume, 2)}")

if height == width == depth:
    print("It's a cube, and the sphere touches all 6 faces!")