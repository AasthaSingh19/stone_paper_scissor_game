from utils import get_computer_choice, get_user_choice
from game_logic import decide_winner

def play_game():
    print(" Welcome to Stone Paper Scissors Game!")
    
    while True:
        user = get_user_choice()
        computer = get_computer_choice()
        
        print(f"\nYou chose: {user}")
        print(f"Computer chose: {computer}")
        
        result = decide_winner(user, computer)
        print(result)
        
        play_again = input("\nPlay again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    play_game()