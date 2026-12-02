# !Using Function and Recursion
def factorial(n):
    if n < 0:
        return "Factorial is not defined"

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)
num = int(input("Enter a Number: "))
print("Factorial:", factorial(num))