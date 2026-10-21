#Function Notes:
#A function is a named set of intructions you can use whenever you want
#Functions let us write code once and use it many times


#Define a Function: Create a function in python using def
#Call a Function: Use the function name followed by parentheses to call it
#Parameter: A placeholder varialbe inside the function definition
#Arugument: A value you pass into a function when you call it

#CREATING A FUNCTION
#Define
def say_hello():
    print("Hello")

#Call the Function
say_hello()


#ARGUMENTS AND PARAMETERS
#function that is going to greet me by name
def greet(name):
    #name is the parameter, placeholder
    print(f"Hello, {name}!") 

#Call the function with an argument
greet("Nikki") #Nikki is the argument, the value we are passing into the function

#parameters have "blanks" that we can fill in with arguments when we call the function

#Why are functions useful?
#Functions are useful because they allow us to reuse code and make our programs more organized and readable. Breaks big problems into smaller, manageable pieces.

print("Welcome")
print("Pick an option...")
print("Goodbye")

def show_menu():
    print("Welcome")
    print("Pick an option...")
    print("Goodbye")

#Call the function as many times as we want to save time and avoid repeating code

#Print vs Return
#A function that prints
def hello_World():
    print("Hello")
#This shows the text to the user but does not give us a value we can use later

#A function that returns
def hello():
    return "Hello!"
#this send a value back to the caller, we can store it in a variable and use it later

#Print is for the user, return is for the program

msg=hello()
print(msg) #Hello!

#Calc function that uses 2 parameters, and will have if/elif based on the operator
def calc(num1, num2):
    operator=input("Choose an operation (+, -, *, /): ")
    #Use if/elif to determine which operation to perform based on the operator

#Fake loop, function calling itself, called recursion, can be used to repeat a function until a condition is met
def define_play():
    #user to be prompted with question if they say y then reprompt, if n break out of loop
    question=input("Do you want to play again? (y/n): ").lower()
    if question=="y":
        play_again()
    else:
        print("Goodbye")

        