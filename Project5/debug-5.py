# # Let's imagine we are a software company that sells security products to large
# businesses.
# # We track our customer contact information in a marketing database.
# # Imagine that when we ask a database to give us back some data, we have the option
# to select either
# # a list or a dictionary. Both return the same five values:
# # Customer name, email, phone, title, total number of users at their company
# # This is what a list from that database might look like.
# # We may not be able to change the order the database returns data in. A dictionary
# would likely
# # be a better fit for making our code a little more readable.
# # But for now now, just fix the error
# db_return = ['Susan James', 'sjames@bigcompany.com', '212-555-1234', 'VP Technical
# Services', 25000]
# print("Customer Contact Information")
# print("============================")
# print(f"Customer Name: {db_return[0]}")
# print(f"Title: {db_return[4]}")
# print(f"Email: {db_return[1]}")
# print(f"Phone: {db_return[2]}")
# print(f"Company has approx. {db_return[5]} staff.")
# # Once the error is fixed:
# # Rewrite this so the data is stored in a dictionary, not in a list.
# # You can keep the same variable name, but use key names that correspond to the
# thing you're actually
# # storing, e.g. 'cust_name'. Then use the dictionary and its keys to retrieve the
# data.
# # You can duplicate the code above down here and work on it, or make a duplicate of
# the whole file
# # and submit more than one debugging exercise. Your choice




# # Project 5 - Debug

# Part 1
# Python list indexes begin at 0.
# The title index was corrected from 4 to 3.
# The staff count index was corrected from 5 to 4.

db_return = [
    'Susan James',
    'sjames@bigcompany.com',
    '212-555-1234',
    'VP Technical Services',
    25000
]

# Retrieves customer information using list indexes
print("Customer Contact Information - List")
print("===================================")
print(f"Customer Name: {db_return[0]}")
print(f"Title: {db_return[3]}")
print(f"Email: {db_return[1]}")
print(f"Phone: {db_return[2]}")
print(f"Company has approx. {db_return[4]} staff.")

# Part 2
# Replaces the list with a dictionary containing key-value pairs.
# Descriptive keys make the code easier to read and understand.

db_return = {
    'cust_name': 'Susan James',
    'cust_email': 'sjames@bigcompany.com',
    'cust_phone': '212-555-1234',
    'cust_title': 'VP Technical Services',
    'total_users': 25000
}

# Retrieves customer information using dictionary keys
print("\nCustomer Contact Information - Dictionary")
print("=========================================")
print(f"Customer Name: {db_return['cust_name']}")
print(f"Title: {db_return['cust_title']}")
print(f"Email: {db_return['cust_email']}")
print(f"Phone: {db_return['cust_phone']}")
print(f"Company has approx. {db_return['total_users']} staff.")