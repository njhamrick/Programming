# Final Project - To-Do List Manager
# Name: Nikki Hamrick
# This program allows users to add, remove, and view tasks.
# Tasks are saved to a text file and reloaded when the program starts.

file_name = "tasks.txt"
tasks = [] # Empty list for storing tasks

# Loads previously saved tasks from the text file
def load_tasks():
    try:
        with open(file_name, "r") as file:
            for line in file:
                tasks.append(line)
    except FileNotFoundError:
        print("No saved tasks found. Starting a new to-do list.")

# Saves all current tasks to the text file
def save_tasks():
    with open(file_name, "w") as file:
        for task in tasks:
            file.write(task)
    print("Your to-do list has been saved.")

# Allows the user to add a new task to the to-do list
def add_task():
    task = input("\nEnter a new task: ")

    if task != "":
        tasks.append(task + "\n")
        print("Task successfully added.")
    else:
        print("Task cannot be empty.")

# Sorts and displays all tasks in alphabetical order
def display_tasks():
    print("\n--- To-Do List ---")

    if not tasks:
        print("Your to-do list is empty.")
    else:
        tasks.sort()
        for task in tasks:
            print(task, end="")

# Allows the user to remove a task from the to-do list
def remove_task():
    if not tasks:
        print("Your to-do list is empty.")
    else:
        display_tasks()
        task = input("\nEnter the task you want to remove: ")

        if task + "\n" in tasks:
            tasks.remove(task + "\n")
            print("Task successfully removed.")
        else:
            print("Task not found.")

# Loads previously saved tasks before displaying the main menu
load_tasks()

# Main program loop that allows the user to manage their to-do list
while True:
    print("\n=== To-Do List Manager ===")
    print("1. View to-do list")
    print("2. Add a task")
    print("3. Remove a task")
    print("4. Save and exit")

    choice = input("\nEnter your choice (1-4): ")

    if choice == "1":
        display_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        save_tasks()
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number from 1-4.")


# References:
# Week 9 Lecture - File Handling
# Week 9 Homework - File Handling