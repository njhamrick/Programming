
#TASK 1: Create a function called greet_user that uses a name as an argument and then prints out a personal greeting message. You can do this with input or static values.
def greet_user(name):
    print(f"It is nice to meet you, {name}!")
greet_user("Bob")


#TASK 2: Make a function called function_calc that takes two numbers as arguments and asks the user for the operation of choice (+, -, *, /) and then performs the operation.
def function_calc(operation1, operation2):
    operator = input("Choose from the following operators: +, -, *, /").lower()
    if operator == "+":
        print (operation1 + operation2)
    elif operator == "-":
        print (operation1 - operation2)
    elif operator == "*":
        print (operation1 * operation2)
    elif operator == "/":
        print (operation1 / operation2)
    else:
        print("Invalid selection")
function_calc(3,9)


#TASK 3: Make a function that returns the length of the function’s argument. The difference is I want you to return the result, instead of printing the result within the function, and then print the returned result. This will happen outside of the function.
def get_length(argument):
    return len(argument)
print(get_length("Hello"))


#TASK 4: This task is when you’ll be creating a “fake” loop.
#Create a function that calls back to itself depending on whether a parameter is met or not. An example would be:
#"Would you like to play again? (y/n) > "
#Should the user say yes, call the function again to restart it. Otherwise, end the function (or just let it play out a simple exit message).

def reset_timer():
    question=input("Would you like to reset the timer? (y/n): ").lower()
    if question == "y":
        reset_timer()
    else:
        print("Okay, the timer will not reset.")
reset_timer()

#REFELCTION:
# •	What concepts do you find most challenging or confusing?
# The fake loop because i had trouble getting it to work and display properly
# •	Do you feel comfortable working with functions, or at least have an idea where you could use them?
#Yes i feel comfotable using them
# •	Do you have any questions about functions particularly? I’ll do my best to respond to your submission.
#I do not have any questions
