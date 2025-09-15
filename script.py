import random
playing = True
num = str(random.randint(0,10))
print("I will generate a number from 0 to 9 and you guess the number one digit at a time")
print("The game ends when you get 1")
while playing:
    guess = input("Enter your guess: ")
    if num == guess:
        print("You have won")
        print(f"The number was {num}")
        break
    else:
        print("Answer is incorrect, please try again")