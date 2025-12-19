# List = [] -> ordered and changeable. Duplicates OK.
# Set = {} -> unordered and immutable, add/remove OK. No duplicates.
# Tuple = () -> ordered and unchangeable. Duplicates OK. Faster.

fruits = ["Apple", "Orange", "Banana", "Coconut"] # List

# x = input("Type the fruit you want to check in the collection: ")

# print(fruits[::-2])

# for fruit in fruits:
#     print(fruit)

# print(dir(fruits))
# print(help(fruits))
# print(len(fruits))

# print(x in fruits)

# fruits[3] = "Pineapple"
# fruits.append("Pineapple")
# fruits.remove(fruits[4]) # or fruits.remove("Pineapple")
# fruits.insert(0, "Avocado")
# fruits.sort()
# fruits.reverse()
# fruits.clear()
# print(fruits.index("Apple"))
# print(fruits.count("Banana"))


cars = {"civic", "celta", "corsa", "up"} # Set

# cars.add("corvete")
# # cars.remove("civic") # remove by name of the item
# cars.pop() # remove the first item, but the Set method is random
# cars.clear()

girls = ("Maria", "Jessica", "Rubia", "Ana", "Ana", "Mariana", "Fabiana", "Susan", "Julia") # Tuple

# print("Clara" in girls)
# print(girls.index("Ana"))
# print(girls.count("Julia"))
for girl in girls:
    print("", girl, "", end=" ", sep=".") # The 'sep' can be used to change the content of empty text area ""
print()


print(girls)