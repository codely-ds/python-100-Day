# !Project :  Student Grade calculator 

"""
! Problem Statement : 
? Create a Python Program that accepts marks in five subjects, Calculates the total percentage and assigns a grade.

! Step 1 : 
* Define grading criteria

percentage              Grade
90 - 100                A+
80 - 89.99              A
70 - 79.99              B
60 - 69.99              C
40 - 59.99              D
Below 40                Fail

! Step 2 : Understand The logic

* 1. Take marks for five subjects
* 2. Check whether every subject marks is between 0 and 100.
* 3. Calculate Total mark
* 4. Calculate Percentage
* 5. Use if-elif-else to determine the grade

! we Using This Formula :
?-  Total = M1 + M2 + M3 + M4 + M5
? - Percentage = Total / 500 * 100
"""

# !================================================

# Subject Grade Calculator
print("===== Grade Calculator =========")

sub1 = float(input("Enter English mark: "))
sub2 = float(input("Enter Maths mark: "))
sub3 = float(input("Enter Python mark: "))
sub4 = float(input("Enter Computer mark: "))
sub5 = float(input("Enter Science mark: "))

# Validate Marks
if not all(0 <= marks <= 100 for marks in [
    sub1, sub2, sub3, sub4, sub5
]):
    print("Invalid marks! Enter Marks between 0 and 100")

else :
    # calculate total and Percentage 
    total = sub1 + sub2 + sub3 + sub4 + sub5
    percentage = total/500 * 100

    print("\n======= Result =========")
    print("Total marks: ", total, "/500")
    print("Percentage: ", round(percentage, 2), "%")

    # ! Grade Calculation :
    if percentage >= 90:
        print("Grade A+")
    elif percentage >= 80:
        print("Grade A")

    elif percentage >= 70:
        print("Grade B")

    elif percentage >= 60:
        print("Grade C")

    elif percentage >= 40:
        print("Grade D")

    else:
        print("Grade Fail")