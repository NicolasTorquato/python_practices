import math

radius = float(input("Type the radius of your circle: "))

area = math.pi*pow(radius, 2)

rounded_area = round(area, 2)

print(f"The area of your circle is {rounded_area}")