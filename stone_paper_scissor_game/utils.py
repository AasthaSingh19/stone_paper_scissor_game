import random

def get_computer_choice():
    return random.choice(["stone", "paper", "scissors"])

def get_user_choice():
    user = input("Enter stone, paper, or scissors: ").lower()
    while user not in ["stone", "paper", "scissors"]:
        print("Invalid choice! Try again.")
        user = input("Enter stone, paper, or scissors: ").lower()
    return user