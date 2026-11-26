# Sum Of Digits
# Logic : Extract the last digit -> add it ti the total -> remove the last digit

num = int(input("Enter a Number :"))
num = abs(num)

total = 0
while num > 0:
    digit = num % 10
    total += digit
    num //= 10
print("Sum of digit :", total)