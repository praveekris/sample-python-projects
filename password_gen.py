import random
import string

def generate_password(length):
    # Combine letters, digits, and symbols
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(length))
    return password

print("--- Password Generator ---")
size = int(input("How many characters? "))
print(f"Your new password: {generate_password(size)}")
