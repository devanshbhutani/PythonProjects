import random  

number = random.randint(1, 10)
guess = int(input("Guess a number between 1 and 10: "))

if guess < 1 or guess > 10:
    print("Please guess a number within the range of 1 to 10.")
elif guess == number:
    print("You guessed correctly!")
else:
    print(f"Sorry, the number was {number}.")