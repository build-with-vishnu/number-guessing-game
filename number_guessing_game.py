import random

print("🎯 Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100.")


number = random.randint(1,100)
guess=0
attempts=0


while guess!=number:
    try:
        guess = int(input("Enter a number: "))
        attempts+=1
    except ValueError:
        print("Please enter a valid number.")
        continue

    if(guess<number):
        print("Too low! Try again.\n")
        attempts+=1
    elif(guess>number):
        print("Too High! Try again.\n")
        attempts+=1
    else:
        print("You won!")

print("You won in "+str(attempts)+" attempts !")