# !Character Frequency : 
"""
Concept : 
    - Character frequency  means counting how many times each 
     character appears in a string.

Example : 
    - input : banana
    - output : b = 1
               a = 3
               n = 2

Logic : 
    1. Take a string from user side 
    2. Create an empty dictionary
    3. Traverse each character using a loop
    4. if the character exits, increase its count
    5. Otherwise, initialize its counts to 1.

"""
# !====================================================
text = input("Enter a String: ")
frequency = {}

for char in text:
    if char in frequency:
        frequency[char] += 1

    else :
        frequency[char] = 1

print("Character Frequency: ")

for char, count in frequency. items():
    print(char, "=", count)