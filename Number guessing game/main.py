import random
import math

GuessStatus=False

try:
    lowerBound=int(input("Enter the lower bound: "))
except ValueError:
    print("Please enter an Integer")
try:
    upperBound=int(input("Enter the upper bound: "))
except ValueError:
    print("Please enter an Integer")

numToGuess=random.randrange(lowerBound,upperBound+1)
rangeSize=upperBound-lowerBound
maxAttempts=math.log(rangeSize,2)

if(int(maxAttempts)<maxAttempts):
    maxAttempts=int(maxAttempts)+1

while maxAttempts > 0:
    try:
        numberGuessed = int(input("Guess the number: "))
    except ValueError:
        print("Please enter an Integer")

    if numberGuessed == numToGuess:
        print("Congratulations!")
        GuessStatus=True
        break

    elif numberGuessed > numToGuess:
        print("Try Again! You guessed too high.")

    elif numberGuessed < numToGuess:
        print("Try Again! You guessed too low.")

    maxAttempts -= 1
    print(f"Attempts left: {maxAttempts}")

if GuessStatus==False:
    print("Better Luck Next Time!")
