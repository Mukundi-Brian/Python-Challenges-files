# I wanted a program that will learn over time and eventually get better at beating me at a game of rock, paper, scissors
# I do not know pytorch though, I will make it using normal python first to see how it works :)

# imports
import random
import json
import time
import rules

file_path = "Personal_Projects/ai_storage_info.json"

# Reading the file
def read_game_file():
    """Returns the saved file of the game and creates a new one if it is empty or not found"""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            game_memory = json.load(file)
            return game_memory
    except (json.JSONDecodeError, FileNotFoundError):
        print("File was empty or not found")
        return {
            "rock":0,
            "paper":0,
            "scissors":0,
            "history": []
        }

memory = read_game_file()
# Saving the game
def save_game(game_memory, last_play):
    """Saves the game to the json file"""
    user_choice, comp_choice, game_outcome = last_play
    if user_choice in game_memory:
        game_memory[user_choice] += 1
    game_memory["history"].append({
        "user_move": user_choice,
        "comp_move": comp_choice,
        "result": game_outcome
    })
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(game_memory, f, indent=4)

def learn(last_situation, my_choice):
    pass

def get_ai_move(last_situation):
    """returns the move the ai thought to play"""

def play_game(ai_choice):
    """Plays the RPS game"""
    last_situation = None
    is_game_running = True
    while is_game_running:
        if last_situation is None:
            comp_choice = random.choice(list(rules.game_mechanics.values()))
        else:
            # comp_choice = get_ai_move(last_situation)
            comp_choice = ai_choice
            if comp_choice not in list(rules.game_mechanics.values()):
                print("Ai played an invalid move")
                continue
        my_choice = input("let's play! Rock, Paper, Scissors? (q to quit): ").strip().lower()
        if my_choice == "q":
            print("Thanks for playing :)")
            break
        try:
            game = rules.play_game_choices(my_choice, comp_choice)
        except KeyError:
            print(f"'{my_choice}' is not acceptable.")
            continue
        time.sleep(1)
        print(game)
        print(f"AI chose: '{comp_choice}'")
        last_situation = (my_choice, comp_choice, game)
        save_game(memory, last_situation)

play_game("rock")
