# Password Generator by Safwan
import secrets, string

def generate_pass(length, use_symbols=True):
    chars = string.ascii_letters + string.digits
    if use_symbols:
        chars += "!@#$%^&*()-_=+<>?"
    return ''.join(secrets.choice(chars) for _ in range(length))

try:
    length = int(input("Enter password length: "))
    symbols = input("Include symbols? (y/n): ").lower() == 'y'
    print("Generated Password:", generate_pass(length, symbols))
except:
    print("Invalid input. Please enter a number.")