# New Programs: Write two Python programs.

# We're reaching the point where your previous programs may be something you might want to go back and revisit,
#  so these programs could be something completely new, or modified versions of things you've already done. Your choice.

# When you're done with these two programs, they should collectively contain at least two examples of well-written, 
# useful functions. At least one should accept a parameter, at least one should return a value. More is generally better.

# One of your programs should also read data from a file, write data to a file, or both.


def check_password(password):
    password_length = len(password)
    if password_length < 8:
        return "Your password is too weak"
    elif password_length < 12:
        return "Your password is sufficient"
    else:
        return "Your password is strong"

password = input("Enter a password: ")
strength = check_password(password)

print(f"Password strength: {strength}")