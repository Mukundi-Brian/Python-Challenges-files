# This code contains the rules for the rock, paper, scissors game

game_mechanics = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper"
}

def play_game_choices(user_choice, ai_choice):
    """Returns a string of win, draw or loss"""
    if user_choice == ai_choice:
        return "draw"
    elif game_mechanics[user_choice] == ai_choice:
        return "win"
    else:
        return "lose"

print(play_game_choices("scissors", "rock"))
