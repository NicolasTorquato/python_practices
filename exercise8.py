# "Given the perimeter of a square, find the area of the circle that fits inside it (inscribed)."
import math

perimeter = float(input("Type the perimeter of your square: "))

side = perimeter/4

diagonal = side * math.sqrt(2)

area_circle = math.pi*pow((diagonal/2), 2)

print(f"Inside of your square, the biggest circle that it can fit has {round(area_circle, 2)}cm²!")