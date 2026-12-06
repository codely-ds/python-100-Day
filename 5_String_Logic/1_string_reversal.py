# ! String Reversal : 
"""
Concept : string reversal means reversing the order of character ina 
          string.

Example : Python 
output  : nohtyP

Logic : 
    1. Take a String from the User 
    2. Use slicing [::-1] to reverse it.
    Display the reversed string.
"""
# !--------------------------------------------------------
text = input("Enter a String : ")
reverse = text[::-1]
print("Original String: ", text)
print("Reversed String: ", reverse)