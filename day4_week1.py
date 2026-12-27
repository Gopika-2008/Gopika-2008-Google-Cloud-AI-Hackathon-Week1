secret = 25
attempts = 0

print("Welcome to Number Guessing Game")

while True:
    guess = int(input("Guess the number: "))
    attempts = attempts + 1

    if guess == secret:
        print("Correct Guess!")
        break
    elif guess < secret:
        print("Guess a bigger number")
    else:
        print("Guess a smaller number")

    if attempts == 5:
        print("Maximum attempts reached")
        break

print("Total attempts:", attempts)
print("Game Over!")
