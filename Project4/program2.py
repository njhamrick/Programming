# New Programs: Write two Python programs.

# We're reaching the point where your previous programs may be something you might want to go back and revisit,
#  so these programs could be something completely new, or modified versions of things you've already done. Your choice.

# When you're done with these two programs, they should collectively contain at least two examples of well-written, 
# useful functions. At least one should accept a parameter, at least one should return a value. More is generally better.

# One of your programs should also read data from a file, write data to a file, or both.

def save_games():
    file_path = "Project4/games.txt"

    with open(file_path, "w") as file:
        file.write("Minecraft\n")
        file.write("Apex Legends\n")
        file.write("Grounded\n")
        file.write("Split Fiction\n")
    print("Your game list has been updated!")

save_games()



