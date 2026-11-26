# ! While Loop : 
# ? A While loop  is used to execute block of code repeatedly as long as a given condition is True.

#* Real Life Example : Imagine an alarm that keep ringing until you switch it off.
# ! ===============================================================================
"""
! Problem : Creating a Number guessing game with limited attempts.
Logic : 
    1. Computer select a secret Number
    2. User gets 5 attempts
    3. Give hints : Too High or Too Low
    4. Stop when the user guesses correctly or attempts finish
"""
# !=======================================================================

import random
secret_number = random.randint(1, 100)
attempts = 5
count = 0

print("====== NUMBER GUESSING GAME =========")
print("Guesses a number between 1 to 100")

while count < attempts:
    guess = int(input("Enter Your guess: "))
    count += 1

    if guess == secret_number:
        print("Congratulations! Correct Guess!")
        print("Attempts used:", count)
        break

    elif guess < secret_number:
        print("To Low ! Try a higher Number.")
    else :
        print("Too High ! Try a higher number.")

    print("Attempts remaining", attempts - count)
else :
    print("Game Over!")
    print("The correct number was", secret_number)