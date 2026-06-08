import random

def Guess_The_Number():
    Number = random.randint(1,100)
    Attempts = 0

    print("Welcome to Guess the number!")
    print("I am thinking of a number between 1 and 100")

    while True:
        try:
            Guess = int(input("User:"))
            difference = abs(Guess - Number)
            Attempts += 1

            if difference == 0:
                print("You win")
                print("You guessed the number in", Attempts, "attempts!")
                break
            elif difference <= 5:
                print("Very, very hot!")
            elif difference <= 10:
                print("Very hot!")
            elif difference <= 20:
                print("Hot!")
            elif difference <= 30:
                print("Warm!")
            elif difference <= 40:
                print("cold.")
            elif difference <= 50:
                print("Very cold.")
            elif difference <= 60:
                print("Very, very cold.")
            elif difference <= 70:
                print("Below freezing.")
            else:
                print("Antartica")
                
        except ValueError:
            print("Input a Number!")

if __name__ == "__main__":
    Guess_The_Number()