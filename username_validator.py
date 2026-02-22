import re

def validate_username(username):
    if len(username) < 5 or len(username) > 15:
        return "Invalid: Username length must be between 5 and 15 characters"

    if username[0].isdigit():
        return "Invalid: Username should not start with a number"

    if not re.match("^[A-Za-z0-9_]+$", username):
        return "Invalid: Only letters, numbers, and underscore allowed"

    return "Valid Username"


username = input("Enter username: ")
result = validate_username(username)
print(result)
