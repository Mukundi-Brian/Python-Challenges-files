# I wanted a program that will learn over time and eventually get better at beating me at a game of rock, paper, scissors
# I do not know pytorch though, I will make it using normal python first to see how it works :)

# Rock, Paper, scissors

# imports
import random
import time

ai_choices = ["rock", "paper", "scissors"]
ai_choice = random.choice(ai_choices)

print(ai_choice)

user_choice = input("Play!. Rock, Paper, Scissors?: ").strip().lower()

if user_choice == "rock" and ai_choice == "paper":
    time.sleep(1)
    print("Ai Wins!!!")
elif user_choice == "paper" and ai_choice == "scissors":
    time.sleep(1)
    print("Ai Wins!!!")
elif user_choice == "scissors" and ai_choice == "rock":
    time.sleep(1)
    print("Ai Wins!!!")
elif user_choice == "rock" and ai_choice == "scissors":
    time.sleep(1)
    print("You Win!")
elif user_choice == "paper" and ai_choice == "rock":
    time.sleep(1)
    print("You Win!")
elif user_choice == "scissors" and ai_choice == "paper":
    time.sleep(1)
    print("You Win!")
else:
    print(f"'{user_choice}' is not acceptable.")
