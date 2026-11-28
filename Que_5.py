#write a python program to take number N as input and print the sum of first N natural numbers
N = int(input("Enter a number: "))
if N < 0:
    print("Please enter a non-negative integer")
else:
    sum = N * (N + 1) // 2
    print("The sum of first", N, "natural numbers is:", sum)
