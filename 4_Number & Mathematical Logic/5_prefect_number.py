# ! Prefect Number : 
"""
Concept : A prefect number is a positive number that is equal to
the sum of its proper divisor(excluding itself).

Example : 
6 = 1 + 2 + 3
    - ThereFore , 6 is a prefect number.

other Example : 28, 496, 8128

- Logic : 
    1. Take a number from the user.
    2. Initialize total = 0
    3. Run a loop  from 1 to n-1.
    4. check whether n %vi == 0.
    5. if true, add i to total.
    6. Compare total with n.
"""

# !----------------------------------------------------
n = int(input("Enter a Number :"))

total = 0
for i in range(1,n):
    if n % i == 0:
        total += i

if n > 1 and total == n:
    print("Prefect Number")
else:
    print("Not a Prefect Number")