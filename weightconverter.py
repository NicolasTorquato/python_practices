# Python weight converter

weight = float(input("Enter your weight: "))
unit = input("Kilograms or Pounds? (K or L): ")

if unit == "K":
    convert = weight * 2.205
    unit_converted = "Pounds"
    print(f"{weight}{unit} is converted to {round(convert, 1)} {unit_converted}") 
elif unit == "L":
    convert = weight / 2.205
    unit_converted = "Kilograms"
    print(f"{weight}{unit} is converted to {round(convert, 1)} {unit_converted}") 
else:
    print(f"{unit} is a invalid unit")
    

