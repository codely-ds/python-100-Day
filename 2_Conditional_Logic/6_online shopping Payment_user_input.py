# ! Project : online shopping Payment
"""
?Real-World Situations : A customer wants to purchase a product online. 

CONDITIONS : 
    - CHECK WHETHER THE PRODUCT IS AVAILABLE.
    - CHECK WHETHER THE CUSTOMER IS LOGGED IN.
    - CHECK WHETHER PAYMENT IS SUCCESSFUL.
"""
# !==============================================
#? Take User Input 
product_available = input("Is this product available? (yes/no):").lower()

if product_available == "yes":
    print("Product is available")

    user_logged_in =input("Are you logged in?(yes/no):").lower()
    if user_logged_in == "yes":
        print("User Logged in successfully.")

        payment_successful = input("is payment successful?(yes/no):").lower()

        if payment_successful == "yes":
            print("order placed successful")

        else:
            print("Payment Failed")

    else:
        print("Please Login First")

else : 
    print("Product is Out of stock")