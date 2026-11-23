# ! Leap Year Checker :
"""
Problem Statement : 
Write a Python Program that takes a year from the user and checks whether its leap year.

! - Step 1 : Understand the Logic 
A year is a leap year if :
    - it is divisible by 400, or
    - it is divisible by 4 but NOT divisible by 100
"""
# !=======================================================

# ! Leap  year Checker 
year = int(input("Enter a Year :"))

if year <= 0:
    print("Invalid year")

elif year % 400 == 0:
    print("Leap Year")

elif year % 4 == 0 and year % 100 != 0:
    print("Leap Year")

else :
    print("Not a Leap Year")