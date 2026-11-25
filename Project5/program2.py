
# Project 5 - Program 2
# Everwynn Adventure Planner
# This program uses lists to track upcoming and completed
# tasks in my Minecraft world, Everwynn.
# Users can add, edit, and complete tasks,
# as well as view their overall adventure progress.

tasks = [   # List containing upcoming adventure tasks
    "Brew Health II Potions",
    "Brew Regeneration Potions",
    "Upgrade 2nd Sword to Netherite",
    "Enchant 2nd Netherite Sword",
    "Build Wither Battleground",
    "Summon the Wither",
    "Defeat the Wither"
]

completed_tasks = [
    "Explore an End City",
    "Find an Elytra",
]    # Empty list used to store completed tasks

def view_tasks(): # Displays upcoming tasks in numbered order
    print("\n--- Upcoming Tasks ---")

    if len(tasks) == 0:
        print("No upcoming tasks!")
    else:
        for i in range(len(tasks)):
            print(f"{i + 1}. {tasks[i]}")

def add_task(): # Adds a new task to the end of the list
    task = input("Enter a new task: ")

    if task == "":
        print("Task cannot be empty.")
    else:
        tasks.append(task)
        print(f"{task} added to upcoming tasks.")

def complete_task(): # Moves a selected task to the completed list
    view_tasks()

    if len(tasks) > 0:
        choice = int(input("Enter task number to complete: "))

        if 1 <= choice <= len(tasks):
            task = tasks.pop(choice - 1)
            completed_tasks.append(task)
            print(f"{task} completed!")
        else:
            print("Invalid task number.")

def edit_task(): # Replaces an existing task with an updated task
    view_tasks()

    if len(tasks) > 0:
        choice = int(input("Enter task number to edit: "))

        if 1 <= choice <= len(tasks):
            new_task = input("Enter updated task: ")

            if new_task == "":
                print("Task cannot be empty.")
            else:
                tasks[choice - 1] = new_task
                print("Task updated.")
        else:
            print("Invalid task number.")

def view_completed(): # Displays all completed adventure tasks
    print("\n--- Completed Tasks ---")

    if len(completed_tasks) == 0:
        print("No tasks completed yet.")
    else:
        for i in range(len(completed_tasks)):
            print(f"{i + 1}. {completed_tasks[i]}")

def view_progress(): # Calculates the percentage of completed tasks
    remaining = len(tasks)
    completed = len(completed_tasks)
    total = remaining + completed

    print("\n--- Adventure Progress ---")
    print(f"Total tasks: {total}")
    print(f"Remaining tasks: {remaining}")
    print(f"Completed tasks: {completed}")

    if total > 0:
        percentage = (completed / total) * 100
        print(f"Progress: {percentage:.2f}%")
    else:
        print("Progress: 0%")

def main(): # Displays the main menu and handles user selections
    print("Welcome to the Everwynn Adventure Planner!")

    while True: # Keeps the menu running until the user chooses to exit
        print("\n--- Main Menu ---")
        print("1. View upcoming tasks")
        print("2. Add a task")
        print("3. Complete a task")
        print("4. Edit a task")
        print("5. View completed tasks")
        print("6. View adventure progress")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_tasks()
        elif choice == "2":
            add_task()
        elif choice == "3":
            complete_task()
        elif choice == "4":
            edit_task()
        elif choice == "5":
            view_completed()
        elif choice == "6":
            view_progress()
        elif choice == "7":
            print("Happy adventuring in Everwynn!")
            break
        else:
            print("Invalid choice. Please try again.")


main() # Starts the program
