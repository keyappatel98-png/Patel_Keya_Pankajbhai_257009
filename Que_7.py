#write a python program to take N numbers as input and print the sum of those N numbers and their average
N = int(input("Enter the number of elements: "))
if N <= 0:
    print("Please enter a positive integer.")
else:
    total_sum = 0
    for i in range(N):
        num = float(input(f"Enter number {i + 1}: "))
        total_sum += num
    print("The sum of the entered numbers is:", total_sum)

    average = total_sum / N
    print("The average of the entered numbers is:", average)
 