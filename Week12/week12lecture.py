#Last week we learn anything new!

#Lists are storing multiple values in order
favgames=["Halo", "Call of Duty", "Gears of War", "Minecraft"]

#Index a list
#indexing a list just means to target a specific value from the list
print(favgames[0]) #Halo
print(favgames[1]) #Call of Duty
print(favgames[2]) #Gears of War
print(favgames[3]) #Minecraft

#Using the Len() function to get the length of a list
print(len(favgames)) #4 Tells us how many items are in the list

#Adding items to a list:
#append() method adds an item to the end of a list
#insert() method adds an item to a specific position in a list

favgames.append("Fortnite")
print(favgames)

favgames.insert(2, "Apex Legends")
print(favgames)

#Common list methods:
#count() method returns the number of times a specified value appears in the list
#remove() method removes a specific item from the list
#sort() method sorts the list in ascending order
#reverse() method reverses the order of the list


#count() method
print(favgames.count("Halo")) #1
print(favgames.count("Grounded")) #0

#remove() method
favgames.remove("Halo")
print(favgames)

favgames.remove("Call of Duty")
print(favgames)

#sort() method
favgames.sort()
print(favgames)

#reverse() method
favgames.reverse()
print(favgames)


#loop through items in a list
for games in favgames:
    print(games)

#Final does not require lists but it is a good idea to know them for future use.




#Dictionaries: Storing labled information in key-value pairs
#Useful when a label matters more than a position
#make a dictionary called player_stats
player_stats = {
    #disctionary values must be health, mana, lvl, gold
    #word:value
    "health": 100,
    "mana": 50,
    "lvl": 10,
    "gold": 1000
}

#lists vs dictionaries
#lists are ordered collections of items indexed by numbers
#dictionaries are unordered collections of key-value pairs indexed by keys, labeled, looked up by name, not position

#accessing values in a dictionary
print(player_stats["health"]) #100

#add and update values in a dictionary
#you can add new key-value pairs to a dictionary by assigning a value to a new key. 
# You can also update existing values by assigning a new value to an existing key.
player_stats["armor"] = 50
print(player_stats)

player_stats["health"] = 80
print(player_stats)

player_stats["mana"] = 75
player_stats["mana"] += 50
print(player_stats)


#keys() and values() methods
#keys() show all dictionary keys
print(player_stats.keys())
#values() show all dictionary values
print(player_stats.values())


#How we can loop through a dictionary
#items() most readable way to loop through a dictionary
for stats, value in player_stats.items():
    print(stats, value)

#loop through values only
for value in player_stats.values():
    print(value)

#loop through keys only
for keys in player_stats.keys():
    print(keys)

#loop through both keys and values
for stats, value in player_stats.items():
    print(f"{stats}: {value}")


#nested dictionaries
#a nested dictionary is a dictionary that contains another dictionary as a value. 
students = {
    
    "student1": {
        "name": "Alice",
        "age": 20,
        "major": "Computer Science"
    },
    "student2": {
        "name": "Bob",
        "age": 22,
        "major": "Mathematics"
    },
    "student3": {
        "name": "Charlie",
        "age": 21,
        "major": "Physics"
    }
}

#accessing values in a nested dictionary
print(students["student1"]["name"]) #Alice

#nested structures can mix lists and dictionaries
#an inner dictionary can contain a list, and a list can contain dictionaries.

students = {
    "student5": {
        "name": "Eve",
        "age": 20,
        "major": "Biology",
        "classes": ["Biology 101", "Chemistry 201", "Physics 301"]
    }
}