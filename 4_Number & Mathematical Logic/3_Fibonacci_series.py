# ! Fibonacci Series :
"""
Concept : 
    - The Fibonacci series is a sequence of a numbers in which each
      new numbers is the sum of the previous two number.

    Example : 
        0, 1, 1, 2, 3, 5, 8, 13, 21, 34
    Logic: 
        1. Take a Number of a terms from the users
        2. Initialize a = 0 and b = 1
        3. Print the first two numbers as applicable
        4. Calculate the next number using a + b
        5. Update a and b
        6. Repeat until all terms 
"""

#!===========================================================
n = int(input("Enter Number of terms : "))
a = 0
b = 1


for i in range(n):
    print(a, end="")

    c = a + b
    a = b
    b = c