# Reverse a Number : 
# Logic :
"""
Extract the last digit -> add it to the reversed
number -> reduced the original number.
"""
#!===============================================
num = int(input("Enter a Number:"))
sign =-1 if num < 0 else 1
num = abs(num)
reverse = 0
while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

print("Reverse Number:", sign * reverse)