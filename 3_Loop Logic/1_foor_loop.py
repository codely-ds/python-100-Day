# ! Loop Fundamental : 
"""
* Concept : A for loop is used to execute a block of code repeatedly for a sequence or a specified range of values.
"""

# !===================================================

"""
problem : Print all problems between 1 and 100 using a for loop.

* Logic : 
    - Iterate through number from 2 to 100.
    - Check weather each number is divisible by any number from 2 to its square root.
    - if no divisor exits, print the number.
"""

def is_prime(num):
    if num <= 1:
        return False

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False

    return True

start = int(input("Enter starting Number: "))
end = int(input("Enter ending Number: "))
print(f"Prime number between {start} and {end}:")

for number in range (max(2, start), end + 1):
    if is_prime(number):
        print(number, end = " ")