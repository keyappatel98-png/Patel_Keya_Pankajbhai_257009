#write a python program to take a number as input and print its multiplication table up to 10
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)
