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

shopping_cart: dict[str, int] = {}