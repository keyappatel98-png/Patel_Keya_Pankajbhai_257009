#write a program to take a number as input and check it is positive, negative or zero
num = float(input("Enter a number: "))
if num > 0:
    print(num, "is a positive number.")
elif num < 0:
    print(num, "is a negative number.")
else:
    print(num, "is zero")