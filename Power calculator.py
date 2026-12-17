base = int(input("Enter the the base number"))
exponent = int(input("Enter the exponent"))
result = 1

for i in range(1, exponent + 1):
    result = result * base
    print(f"Step", i, "= result", result)

print(f"Answer:",base, "to the power of", exponent, "=", result)