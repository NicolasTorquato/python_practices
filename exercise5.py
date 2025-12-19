import math

radius = float(input("Type the radius of your sphere: "))

volume = ((4/3)*math.pi)*pow(radius, 3)

if radius <= 0:
    print("Error!")
else:
    print(f"The volume of your sphere is {round(volume, 2)}cm³")