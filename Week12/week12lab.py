#List Methods
cart=["bread", "milk", "cheese", "eggs", "avocado", "avocado", "salt"]

print(len(cart)) #7

print(cart[4]) #avocado

cart.append("chicken")
print(cart)

cart.insert(4, "avocado")
print(cart)

print(cart.count("avocado")) #3

cart.remove("eggs")
print(cart)

cart.sort() #lists in alphabetical order (ascending order)
print(cart)

cart.reverse() #lists in reverse order (descending order)
print(cart)



#Dictionary Methods
shopping_cart= {
    "bread": 0,
    "milk": 1,
    "cheese": 1,
    "eggs": 1,
    "avocado": 3,
    "salt": 1
}
print(shopping_cart)

print(shopping_cart["avocado"])

shopping_cart["pepper"]=1
print(shopping_cart)

shopping_cart["milk"]=2
print(shopping_cart)

print(shopping_cart.keys()) #returns all the keys in the dictionary
print(shopping_cart.values()) #returns all the values in the dictionary

for keys in shopping_cart.keys():
    print(keys)

for values in shopping_cart.values():
    print(values)

for items, values in shopping_cart.items():
    print(f"{items}: {values}")


customers = {
    "ID001": {
        "name": "Jason",
        "items_bought": ["bread", "milk", "eggs"],
        "total_spent": 15.50
    },
    "ID002": {
        "name": "Samantha",
        "items_bought": ["cheese", "avocado", "salt"],
        "total_spent": 25.00
    },
    "ID003": {
        "name": "Michael",
        "items_bought": ["bread", "cheese", "milk", "eggs"],
        "total_spent": 30.75
    }
}

print(customers["ID001"]["name"]) #Jason
print(customers["ID003"]["items_bought"]) #['bread', 'cheese', 'milk', 'eggs']


#I learned how to easily create and manipulate lists and dictionaries. I also learned how to loop through them and access their values. I found it interesting to see how nested dictionaries can be used to store more complex data structures. Overall, I feel confident in using these data structures in my future projects.
#I think using both lists and dictionaries would be a good idea for my project if i were to do it on my current minecraft world. I could use a list to store the items in my inventory and a dictionary to store the stats of my character. This would allow me to easily access and manipulate the data as needed.