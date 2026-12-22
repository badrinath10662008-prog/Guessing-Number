import random
secret_number = random.randint(1,50)
guess = None
attempts = 0
max_attempts = 5
while guess != secret_number and attempts < max_attempts:
    guess = int(input("guess a number between 1 and 50: "))
    attempts += 1
    if guess == secret_number:
        print("guess is correct!")
        print(f"it took you {attempts} attempts.")
    elif attempts == max_attempts:
        print(f"game over! the secret number was {secret_number}.")
    elif guess < secret_number:
        print("guess is low")
    else:
        print("guess is high")
