rows = int(input("Please Enter the total number of rows :"))
number = 2
print("Floyd's Triangle")

for i in range (2, rows + 1):
    for j in range(2, i + 2):
        print(number, end=' ')
        number = number + 2
    print()