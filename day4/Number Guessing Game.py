import random
secret = random.randint(1,20)
attempt=5
while attempt>0:
    n=int(input("Guess the number :"))
    if n==secret:
        print("Correct answer!!")
        break
    elif n>secret:
        print("Guessed number is high")
    else:
        print("Guessed number is low")
    attempt-=1
    if attempt == 0:
        print(f"Game over! The correct number was {secret}")
    else:
        print(f"Attempts left : {attempt}")
