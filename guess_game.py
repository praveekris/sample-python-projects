import random

secret_number = random.randint(1, 20)
attempts = 0

print("--- Guess the Number (1 to 20) ---")

while True:
    guess = int(input("Take a guess: "))
    attempts += 1
    
    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print(f"Correct! You found it in {attempts} tries.")
        break
