import random

secret_number = random.randint(1, 100)
max_attempts = 7
attempts = 0

while attempts < max_attempts:
    user_guess = int(input("Guess a number between 1 and 100: "))
    attempts += 1
    remaining_attempts = max_attempts - attempts

    if user_guess == secret_number:
        print(f"You guessed the number! It was {secret_number}")
        print(f"Attempts used: {attempts}")
        break
    elif user_guess < secret_number:
        print("The secret number is higher.")
    else:
        print("The secret number is lower.")
    print(f"Remaining attempts: {remaining_attempts}")
    if remaining_attempts == 0:
        print(f"Game over! The secret number was {secret_number}")

