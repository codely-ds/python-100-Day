# Palindrome Number : 
"""
Definition : A number that remains the same when reversed
Example : 121 -> 121
"""
#!=================================================
num = int(input("Enter a Number: "))
original = num
temp = num
reverse = 0
if num < 0:
    print("Not a Palindrome")
else:
    while temp > 0:
        digit = temp % 10
        reverse = reverse * 10 + digit
        temp //= 10
    if original == reverse:
        print("Palindrome Number")
    else : 
        print("Not A Palindrome")