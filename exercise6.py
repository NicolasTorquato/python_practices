import math

height = float(input("Type the height of your triangle: "))
width = float(input("Type the width of your triangle: "))

hipotenuse = math.sqrt(pow(height, 2) + pow(width, 2))

print(f"The hipotenuse of your triangle is {round(hipotenuse, 2)}cm")