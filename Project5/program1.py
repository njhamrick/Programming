# Project 5 - Program 1
# Everwynn Tower Enchantment Room Inventory Manager
# This program uses a dictionary to store items and their quantities
# in the enchantment room of my Minecraft tower.
# Users can view, add, remove, and search for items,
# as well as calculate the total inventory.

inventory = { # Dictionary containing item names and quantities
    "TORCH FLOWER": 1,
    "POT": 2,
    "SPRUCE SAPLING": 1,
    "CANDLE": 7,
    "LANTERN": 3,
    "BOOKSHELF": 31,
    "ENDER CHEST": 1,
    "ENCHANTING TABLE": 1,
    "PAINTING": 13,
    "MAGENTA CARPET": 19,
    "DRAGON EGG": 1,
    "OBSIDIAN": 16,
    "CRYING OBSIDIAN": 8,
    "DRAGON HEAD": 1
}

def view_inventory(): # Displays each item and its quantity
    print("\n--- Enchantment Room Inventory ---")

    for item, quantity in inventory.items():
        print(f"{item}: {quantity}")

def add_item(): 	# Adds a new item or increases an existing quantity
    item = input("Enter item name: ").upper() # Converts user input to uppercase to match dictionary keys
    quantity = int(input("Enter quantity to add: "))

    if quantity <= 0:
        print("Quantity must be greater than zero.")
    elif item in inventory:
        inventory[item] += quantity
        print(f"{item} quantity updated.")
    else:
        inventory[item] = quantity
        print(f"{item} added to inventory.")

def remove_item(): 	# Removes a specified quantity from the inventory
    item = input("Enter item name: ").upper() # Converts user input to uppercase to match dictionary keys

    if item in inventory:
        quantity = int(input("Enter quantity to remove: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
        elif quantity > inventory[item]:
            print("Not enough items in inventory.")
        else:
            inventory[item] -= quantity

            if inventory[item] == 0:  # Deletes the dictionary entry if the quantity reaches zero
                del inventory[item]

            print(f"{item} inventory updated.")
    else:
        print("Item not found in inventory.")

def search_item(): # Searches the dictionary for a specific item
    item = input("Enter item name: ").upper() # Converts user input to uppercase to match dictionary keys

    if item in inventory:
        print(f"{item}: {inventory[item]}")
    else:
        print("Item not found in inventory.")

def total_inventory(): # Calculates the total items and unique item types
    total = sum(inventory.values())

    print(f"Unique item types: {len(inventory)}")
    print(f"Total items: {total}")

def main(): # Displays the main menu and handles user selections
    print("Welcome to Everwynn Tower!")
    print("Enchantment Room Inventory Manager")

    while True: # Keeps the menu running until the user chooses to exit
        print("\n--- Main Menu ---")
        print("1. View inventory")
        print("2. Add item")
        print("3. Remove item")
        print("4. Search for item")
        print("5. Calculate total inventory")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_inventory()
        elif choice == "2":
            add_item()
        elif choice == "3":
            remove_item()
        elif choice == "4":
            search_item()
        elif choice == "5":
            total_inventory()
        elif choice == "6":
            print("Thank you for visiting Everwynn Tower!")
            break
        else:
            print("Invalid choice. Please try again.")


main() # Starts the program