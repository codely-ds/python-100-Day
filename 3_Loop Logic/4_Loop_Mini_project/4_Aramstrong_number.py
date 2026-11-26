# AramStrong Number : 
"""
Definition :
    A number equal to the sum of its digit raised to the
    power of the number of digits.
Example : 153 = 1^3 + 5^3 + 3^3 = 153
"""
# !------------------------------------------------
num = int(input("Enter a Number: "))
original = num
temp = num
if num < 0:
    print("Not a Armstrong Number")
else:
    digits = len(str(num))
    total = 0
    while temp > 0:
        digit = temp % 10
        total += digit ** digits
        temp //= 10
    if total == original:
        print("Armstrong Number")
    else:
        print("Not an Armstrong Number")