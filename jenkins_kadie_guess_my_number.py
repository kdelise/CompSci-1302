import random

randomnumber = random.randint(1,100)

print('I have generated a random number between 1 and 100. You have 10 attempts to guess the number.')

for n in range(1, 11):
    print(f'Guess {n}:', end='')
    guess = int(input())

    if guess == randomnumber:
        print("You have correctly guessed the random number!")
        break

    elif guess < randomnumber:
        print("The number you have guessed is lower than my random number. Try again!")
    
    elif guess > randomnumber:
        print("The number you have guessed is greater than my random number. Try again!")

else:
    print("You have ran out of attempts. Sorry!")
