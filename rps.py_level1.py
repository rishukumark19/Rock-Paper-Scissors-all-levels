# Rock Paper Scissors
"""
Main flow fo game:
    -The player makes a choice.
    -The computer makes a choice.
    -The choices are compared.
    -A winner is declared for the round."""
import random

print(
    """
    Make your choice (1/2/3):
    1: rock
    2: paper
    3: scissors
    """
)
player_choice = int(input("Enter player choice: "))
computer_choice = random.randint(1, 3)

if player_choice == computer_choice:
    print("It's a Draw")
elif player_choice == 1 and computer_choice == 2:
    print("Computer won!")
elif player_choice == 1 and computer_choice == 3:
    print("You won!")
elif player_choice == 2 and computer_choice == 1:
    print("You won!")
elif player_choice == 2 and computer_choice == 3:
    print("Computer won!")
elif player_choice == 3 and computer_choice == 1:
    print("Computer won!")
elif player_choice == 3 and computer_choice == 2:
    print("You won!")
