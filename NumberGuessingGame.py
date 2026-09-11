# 
# RandomNumber between 1 and 100
# Indicate if player guess is higher indicate "Too high!"
# If player guess is lower than RandomNumber "Too low!"
import random

randomnumber = random.randrange(1, 101)
while True:
    guess = int(input("Guess the number between 1 and 100: "))
    if guess == randomnumber:
        print(f"Congratulations! you guessed the hidden number {randomnumber}")
        break
    elif guess > randomnumber:
        print("Too High!")
    elif guess < randomnumber:
        print("Too Low!")
    else:
        print("Please enter a valid number")
