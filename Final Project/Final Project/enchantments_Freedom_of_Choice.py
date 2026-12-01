# Final Project - Minecraft Villager Trading Hall
# Name: Nikki Hamrick
# This program will track librarian enchantment trades
# and calculate the cost of purchasing enchanted books.

librarians = { # Dictionary containing enchantments and their emerald prices
    "INFINITY": 9,
    "FORTUNE III": 12,
    "MENDING": 12,
    "SILK TOUCH": 6,
    "LOOTING III": 25,
    "PROTECTION IV": 27,
    "SHARPNESS V": 35,
    "FEATHER FALLING IV": 36,
    "UNBREAKING III": 36
}

shopping_list = {} # Empty dictionary for storing desired enchantments and quantities


# Calculates and returns the total emerald cost of a purchase
def calculate_cost(price, quantity):
    return price * quantity

# Displays all available enchantments and their emerald prices
# Adds selected enchantments and quantities to the shopping list
# Displays all available enchantments and their emerald prices
def display_enchantments():
    print("\n--- Available Enchantments ---")
    for enchantment, price in librarians.items():
        print(f"{enchantment}: {price} emeralds")
def add_enchantment():
    display_enchantments()
    enchantment = input("\nEnter the enchantment you want: ").strip().upper()

    if enchantment in librarians:
        try:
            quantity = int(input("How many books would you like? "))
        except ValueError:
            print("Invalid quantity. Please enter a whole number.")
            return

        if quantity > 0:
            if enchantment in shopping_list:
                shopping_list[enchantment] += quantity
            else:
                shopping_list[enchantment] = quantity

            print(f"{quantity} {enchantment} book(s) added to your shopping list.")
        else:
            print("Quantity must be greater than zero.")
    else:
        print("Enchantment not found.")

# Displays the shopping list and calculates the total emerald cost
def display_shopping_list():
    print("\n--- Shopping List ---")
    total = 0

    if not shopping_list:
        print("Your shopping list is empty.")
    else:
        for enchantment, quantity in shopping_list.items():
            price = librarians[enchantment]
            cost = calculate_cost(price, quantity)
            total += cost

            print(f"{enchantment} x{quantity}: {cost} emeralds")

        print(f"\nTotal cost: {total} emeralds")

# Removes a selected enchantment from the shopping list
def remove_enchantment():
    if not shopping_list:
        print("\nYour shopping list is empty.")
    else:
        display_shopping_list()
        enchantment = input("\nEnter the enchantment to remove: ").strip().upper()

        if enchantment in shopping_list:
            del shopping_list[enchantment]
            print(f"{enchantment} removed from your shopping list.")
        else:
            print("Enchantment not found in your shopping list.")

# Main program loop that allows the user to navigate the trading hall
while True:
    print("\n=== Everwynn Villager Trading Hall ===")
    print("1. View available enchantments")
    print("2. Add enchantment to shopping list")
    print("3. View shopping list and total cost")
    print("4. Remove enchantment from shopping list")
    print("5. Exit program")

    choice = input("\nEnter your choice (1-5): ").strip()

    if choice == "1":
        display_enchantments()
    elif choice == "2":
        add_enchantment()
    elif choice == "3":
        display_shopping_list()
    elif choice == "4":
        remove_enchantment()
    elif choice == "5":
        print("\nThank you for visiting Everwynn's Trading Hall!")
        break
    else:
        print("Invalid choice. Please enter a number from 1-5.")


# References:
# Project 5, Program 1 - Everwynn Tower Enchantment Room Inventory Manager