import math

# 2*pi*r

diameter = float(input("Type the diameter of your circle: "))

radius = diameter/2
circle_circumference = 2*math.pi*radius
rounded_circle_circumference = round(circle_circumference, 2)

if diameter <= 0:
    print("Error!")
else:
    print(f"The circumference of your circle is {rounded_circle_circumference}")