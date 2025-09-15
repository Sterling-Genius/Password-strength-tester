import re

def check_password_strength(password):
    if len(password) < 8:
        return "Weak: Too short (minimum 8 characters)."
    if not re.search(r'[A-Z]', password):
        return "Weak: Missing uppercase letter."
    if not re.search(r'[a-z]', password):
        return "Weak: Missing lowercase letter."
    if not re.search(r'\d', password):
        return "Weak: Missing number."
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return "Weak: Missing special character."
    common_patterns = ["123456", "password", "qwerty"]
    if any(pattern in password.lower() for pattern in common_patterns):
        return "Weak: Contains common pattern."
    return "Strong: Meets all criteria!"

while True:
    user_password = input("Enter a password to test (or 'quit' to exit): ")
    if user_password.lower() == 'quit':
        break
    result = check_password_strength(user_password)
    print(result)
