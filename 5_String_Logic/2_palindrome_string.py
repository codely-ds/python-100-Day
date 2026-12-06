# ! PALINDROME STRING : 
"""
CONCEPT :  
    - A Palindrome String is a string that remains the same when reverse.

Example : Madam, level, radar

Logic : 
    1. Take a string from the user.
    2. Convert it to lowercase.
    3. Reverse the String [::-1]
    4. Compare the original and reversed string 
    5. If both are equal, it is a Palindrome.
"""
# !---------------------------------------------------------------------
text = input("Enter a String : ")
text = text.lower()
reverse = text[::-1]

if text == reverse:
    print("Palindrome String")
else:
    print("Not a Palindrome String")