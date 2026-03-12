import re

def check_password_strength(password):
    
    length = len(password)
    has_upper = re.search(r"[A-Z]", password)
    has_lower = re.search(r"[a-z]", password)
    has_digit = re.search(r"[0-9]", password)
    has_special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)

    score = 0

    if length >= 8:
        score += 1
    if has_upper and has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_special:
        score += 1

    if score == 4:
        return "Strong Password"
    elif score == 3:
        return "Medium Password"
    else:
        return "Weak Password"


password = input("Enter your password: ")

strength = check_password_strength(password)

print("Password Strength:", strength)