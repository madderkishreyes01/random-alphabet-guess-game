import random

print("Welcome to the random alphabet guessing game !")
guess = input("Enter your guess (a single alphabet): ")

random_alphabet = chr(random.randint(ord('a'), ord('z')))
ord_guess = 0

while ord_guess != ord(random_alphabet):
    if ord_guess < ord(random_alphabet):
        print("Too low! Try again.")
    elif ord_guess > ord(random_alphabet):
        print("Too high! Try again.")

    ord_guess = ord(input("Enter your guess (a lowercase letter): "))

print("Congratulations! You've guessed the secret alphabet.")

