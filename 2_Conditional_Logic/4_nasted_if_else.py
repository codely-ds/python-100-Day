# ! WHAT IS NESTED IF-ELSE :
"""
A NESTED IF-ELSE MEANS WRITING ONE if-else statement inside another if-else statement
-> it is useful when we need to check multiple conditions step by step.
"""

# REAL WORLD EXAMPLE : ATM CASH WITHDRAW SYSTEM .
#? EXAMPLE : ATM WITHDRAWAL SYSTEM 
"""
CONDITIONS : 
    1. CHECK WHETHER THE ATM CARD IS VALID
    2. IF VALID, CHECK THE PIN
    3. IF SUFFICIENT BALANCE IS AVAILABLE, ALLOW WITHDRAW
"""

#!=======================================================================
card_valid = True
correct_pin = 1234
account_balance = 100000

card = input("Is Your ATM card valid? (yes/no): ")
if card == "yes":
    pin = int(input("Enter your ATM PIN: "))
    if pin == correct_pin:
        amount = int(input("Enter withdrawal amount: "))
        if amount > 0:
            if amount <= account_balance:
                account_balance -= amount
                print("Withdrawal Successfully")
                print("Remaining Balance", account_balance)

            else:
                print("Insufficient Balance")

        else :
            print("Invalid Withdrawal Amount")

    else:
        print("Incorrect Pin")

else:
    print("Invalid Atm Card")