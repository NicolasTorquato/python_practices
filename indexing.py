# [start : end : step]

credit_number = "1234-5678-9012-3456"

# print(credit_number[0])
# print(credit_number[0:4]) # OR print(credit_number[:4])
# print(credit_number[5:9])
# print(credit_number[5:]) # This way python assumes that you want everything until the end of the string
# print(credit_number[-1])
# print(credit_number[::4]) # if each : is null, python will just complete the first as "from the position 0" and "to the end of the string", and then the last one is just the spaciment between the data from the string it will show

last_digits = credit_number[-4::1] # It starts on position 15 and stops on the last position, increasing by 1
print(f"XXXX-XXXX-XXXX-{last_digits}")

reverse_credit_number = credit_number[::-1]
print(f"Reverse credit number: {reverse_credit_number}")
