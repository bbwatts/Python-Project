#let user guess a secret random number between 1 and 100

import random

secret_number = random.randint(1, 100)
#see how many attempts it takes the user to guess the number
attempts = 0

while True:
    try:
        guess = int(input("Guess the secret number (1-100): "))
    except ValueError:
        print("Error: Please enter a number.")
        continue
    attempts += 1
#check if input is correct format, if not print error message and continue the loop
    if guess < 1 or guess > 100:
        print("Error: Please enter a number between 1 and 100.")
        continue
#check if number is correct, too high, or too low
    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
#if numner is correct, print the number of attempts it took to guess the number and break the loop
    else:
        print(f"Congratulations! You guessed the number in {attempts} attempts.")
        break