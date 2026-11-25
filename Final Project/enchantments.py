# Final Project - Minecraft Villager Trading Hall
# Name: [Your Name]
# This program will track librarian enchantment trades
# and calculate the cost of purchasing enchanted books.

librarians = { # Dictionary containing enchantments and their emerald prices
    "INFINITY": 9,
    "FORTUNE III": 12,
    "MENDING": 16,
    "SILK TOUCH": 17,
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