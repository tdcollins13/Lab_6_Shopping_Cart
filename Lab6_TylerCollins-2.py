"""
File Name: Lab6_TylerCollins-2
Author: Tyler D. Collins
Date: 2/18/2026

Purpose: The purpose of this program is to utilize a dictionary and while loops 
to simulate a customer adding items to a virtual shopping cart that the program 
builds and outputs for the user. Upon running this program, the user is 
prompted to enter an item they wish to add to their cart in addition to the 
desired quantity. The user may continue to add items or input certain commands 
(view or remove) to view or alter their cart. When finished adding to the cart, 
the user can input the 'checkout' command which outputs the total contents of 
the cart and ends the program.
"""

# Dictionary to contain shopping items entered by the user
shopping_cart: dict[str, int] = {}

# Output greeting message and program instructions w/ command options
print("Welcome to Tyler's Supermarket!\n")
print("When prompted, please enter an item you wish to add to your cart.")
print("Or, enter one of the following commands:\n"
      "-- 'view' to see the contents of your cart\n"
      "-- 'remove' to remove an item from your cart\n"
      "-- 'checkout' to finish shopping\n")

# Begin while loop that allows user to add, remove, or view items in their 
# cart depending on their response to the input prompt that starts each 
# iteration.
user_input: str = ""
while user_input != "checkout":

    # Prompt user to input an item and the desired quantity to add to their cart
    user_input = str(input("What would you like? "))

    # When 'view' command entered, output the current contents of the user's 
    # cart, or notify user that the cart is empty
    if user_input == 'view':
        print("\n-- YOUR CART --")
        if shopping_cart:
            for item, quantity in shopping_cart.items():
                print(f"{item}: {quantity}")
        else:
            print("  ***EMPTY***  ")
        print("---------------\n")
    
    # When 'checkout' command entered, break while loop preventing further items
    # from being added
    elif user_input == 'checkout':
        break
    
    # When 'remove' command entered, prompt user to enter item they wish to 
    # remove. If item exists in the cart, user will be prompted for a quantity 
    # of the item to remove and corresponding changes to the cart will be made
    elif user_input == "remove":
        item_to_remove = str(input("What would you like to remove? "))
        if item_to_remove in shopping_cart:
            remove_quantity = int(input(f"Remove how many {item_to_remove}? "))
            # Notify user if an invalid quantity of the item to remove is input
            while remove_quantity > shopping_cart[item_to_remove]:
                print(f"Entered quantity of {item_to_remove} to remove exceeds "
                      f"current cart quantity ({shopping_cart[item_to_remove]})."
                      " Please try again.")
                # Ask user to reenter an appropriate quantity
                remove_quantity = int(input(f"Remove how many {item_to_remove}? "))
            # Remove items requested and provide an update of item total in cart
            shopping_cart[item_to_remove] -= remove_quantity
            print(f"> {remove_quantity}x {item_to_remove} removed from cart. "
                  f"{shopping_cart[item_to_remove]}x {item_to_remove} remain.\n")
            # Remove the item from the shopping cart dictionary if none remain
            if shopping_cart[item_to_remove] == 0:
                del shopping_cart[item_to_remove]
        elif item_to_remove not in shopping_cart:
            print(f"{item_to_remove} is not in your cart.")

    # When an item is input, prompt user for corresponding quantity and add 
    # the input item/quantity to the shopping cart
    else:
        item_quantity = int(input(f"How many? "))
        if user_input in shopping_cart:
            shopping_cart[user_input] +=  item_quantity
            print(f"> {item_quantity} more {user_input} added to cart\n")
        else:
            shopping_cart[user_input] = item_quantity
            print(f"> {item_quantity}x {user_input} added to cart. "
                  f"{shopping_cart[user_input]} total {user_input} in cart.\n")

# Output the total contents of the cart and goodbye message when user enters 
# the 'checkout' command
print("\n-- FINAL CART --")
if shopping_cart:
    for item, quantity in shopping_cart.items():
        print(f"{item}: {quantity}")
else:
    print("  ***EMPTY***  ")
print("----------------\n")
print("Thank you for shopping at Tyler's Supermarket!\n")