# ! Project : online shopping Payment
"""
?Real-World Situations : A customer wants to purchase a product online. 

CONDITIONS : 
    - CHECK WHETHER THE PRODUCT IS AVAILABLE.
    - CHECK WHETHER THE CUSTOMER IS LOGGED IN.
    - CHECK WHETHER PAYMENT IS SUCCESSFUL.
"""
# !==============================================
product_available = True
user_logged_in = True
payment_successful = True

if product_available:
    print("Product is Available")

    if user_logged_in:
        print("User Logged in Successful")

        if payment_successful:
            print("Order Placed Successful")
        else:
            print("Payment Failed")

    else:
        print("Please login first")

else : 
    print("Product is out of stock")