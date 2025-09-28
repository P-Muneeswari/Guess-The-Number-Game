import random

print("🎲 Welcome to Guess the Number Game 🎲")
number = random.randint(1, 20)  # computer picks a number
attempts = 0

while True:
    guess = int(input("Enter your guess (1–20): "))
    attempts += 1
    
    if guess < number:
        print("Too low! Try again.")
    elif guess > number:
        print("Too high! Try again.")
    else:
        print(f"🎉 Congratulations! You guessed it in {attempts} tries.")
        break
