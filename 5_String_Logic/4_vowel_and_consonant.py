# ! Vowel and consonant : 
"""
Concept :Vowel are a, e, i, o, u . All  other English 
         alphabet latter are consonants.

Logic : 
    1. Take a string from the user
    2. Convert it into lowercase
    3. Traverse every character
    4. check whether it is an alphabet
    5. if it belongs to vowels, increase the vowel count
    6. Otherwise, increase the consonant count
"""

text = input("Enter a String : ")
vowels = 0
consonant = 0

for char in text.lower():

    if char.isalpha():
        if char in "aeiou":
            vowels += 1
        else:
            consonant += 1

print("Vowels:", vowels)
print("Consonants:", consonant)