import random

# Computer generates random number between 1 and 100
target_number = random.randint(1, 100)

while True:
    user_guess = int(input("Guess the number between 1 and 100: "))

    if user_guess == target_number:
        print("Congratulations! You guessed correctly.")
        break
    elif user_guess < target_number:
        print("Your guess is too low.")
    else:
        print("Your guess is too high.")
