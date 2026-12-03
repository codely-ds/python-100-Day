# ! GCD AND LCM : 
"""
GCD : Greatest Common Division
Concept : The largest number that divides two number exactly.
LCM : Least Common Multiple
Concept : The smallest positive number that is divisible both number

Example : 12 and 10
GCD = 6
LCM = 36

- LOGIC : 
    GCD USING Euclidean Algorithms
      1. Take two number a and b
      2. Divided a by b and find the reminder
      3. Replace a with b
      4. Replace b with the number
      5. Repeat until b == a
      6. The remaining a is the GCD.
    
    LCM : Multiply both number and divided by their GCD.
"""

#!========================================================================
#* CODE
#!========================================================================
a = int(input("Enter first number : "))
b = int(input("Enter second number : "))

x = a
y = b

while b != 0:
    a,b = b,a % b
gcd = a

if gcd == 0:
    lcm = 0
else:
    lcm = abs(x * y)// gcd
print("GCD:", gcd)
print("LCM:", lcm)