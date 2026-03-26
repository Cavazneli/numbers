import random

print("I have thought of a number between 1 and 100. Can you guess it?")

secret_number = random.randint(1, 100)
guess = None

while guess != secret_number:
    guess = int(input("Your guess: "))
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print(f"Congratulations! You guessed it right: {secret_number}")
