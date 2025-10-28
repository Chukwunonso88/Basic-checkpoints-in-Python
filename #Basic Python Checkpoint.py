#Basic Python Checkpoint

import random

secret_number = random.randint(1, 100)

while True:
        user_guess = int(input("guess the secret number: "))
        
        if user_guess == secret_number:
            print( "👍yay, you guessed right.")
            break
        elif user_guess > secret_number:
            print("Too high, guess lower")
        elif user_guess < secret_number:
            print("Too low, guess higher")