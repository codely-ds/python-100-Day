# Factorial of a Number :
"""
Concept : 
    -> The Factorial of a non-negative integer is the
       product of all positive integer from 1 up to
       that number.
    -> it is represented by the symbol !.
Example : 5! = 5x4x3x2x1 = 120
Spacial Case : 0!=1
"""
"""
Logic :
    1. Take a Number from the user
    2. Initialize factorial = 1
    3. Start a loop from 1 to the given number
    4. Multiply each number with factorial
    5. Display the result.
"""
#!-------------------------------------------------
# ? Using For Loop 
num = int(input("Enter a Number :"))
factorial = 1
for i in range(1, num + 1):
    factorial = factorial * i
print("Factorial :", factorial)