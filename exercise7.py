# give me an area of a square and I'll give you the lenght of it's diagonal
import math

area = float(input("Type the area of your square: "))

side = math.sqrt(area)

hipotenuse = math.sqrt(pow(side, 2)*2)

print(f"The diagonal of your square is {round(hipotenuse, 2)}cm!")