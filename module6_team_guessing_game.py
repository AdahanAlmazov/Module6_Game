#Adahan
#11/12/2025

import random
import math

def guess_number():
    number = random.randint(1, 100)
    attempts = 0

    print("\nWelcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100...")

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        attempts += 1

        if guess < number:
            print("Too low! Try again.")
        elif guess > number:
            print("Too high! Try again.")
        else:
            print(f"Correct! You guessed it in {attempts} tries.")
            break


# Main program loop
play_again = "Y"

while play_again.upper() == "Y":
    guess_number()
    play_again = input("Would you like to play again? (Y/N): ")

print("Thanks for playing! Goodbye!")
