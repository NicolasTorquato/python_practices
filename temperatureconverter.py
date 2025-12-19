# Python temperature converter

unit = input("Is this temperature in Celsius of Fahrenheit (C/F): ")
temp = float(input("Enter the temperature: "))

if unit == "C":
    convert = (temp * 2)+30
    unitconv = "Fahrenheit"
    print(f"{temp} {unit} turns into {round(convert, 1)} {unitconv}")
elif unit == "F":
    convert = (temp - 30)/2
    unitconv = "Celsius"
    print(f"{temp} {unit} turns into {round(convert, 1)} {unitconv}")
else:
    print("Invalid unit")   