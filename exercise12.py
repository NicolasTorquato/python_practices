username = input("Enter your username: ")

# print("Username too long") if len(username) > 12 else None
# spaces = username.rfind(" ")
# print("Username must not contain spaces") if not spaces == -1 else None
# digits = username.isalpha()
# print("Username must not contain digits") if not digits else None

if len(username) > 12:
    print("Username must be less than 12 characters")
elif not username.find(" ") == -1:
    print("Username must not contain spaces")
elif not username.isalpha():
    print("Username must not contain digits")
else:
    print(f"Welcome {username}")