# ! if-elif-else statement
"""
Concept : Use Elif when you need to check multiple conditions.
"""

# ! Check Student Result : 
marks = int(input("Enter Your marks: "))

# Condition
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")