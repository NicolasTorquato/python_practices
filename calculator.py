#Python calculator

num1 = float(input("Enter the first number: "))
operator = input("Enter an operator (+, -, *, /): ")
num2 = float(input("Enter the secound number: "))

if operator == "+":
    calc = num1 + num2
elif operator == "-":
    calc = num1 - num2
elif operator == "*":
    calc = num1 * num2
elif operator == "/":
    calc = num1 / num2
else:
    print(f"{operator} is not a valid operator")

print(f"{num1} {operator} {num2} = {round(calc, 3)}")