import random

# Initialize scores
user_score = 0
computer_score = 0

print("=== Rock Paper Scissors Game ===")
print("Instructions:")
print("Choose Rock, Paper, or Scissors.")
print("Rock beats Scissors")
print("Scissors beats Paper")
print("Paper beats Rock")

while True:
    # User input
    user_choice = input("\nEnter Rock, Paper, or Scissors: ").lower()

    # Validate input
    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Please enter Rock, Paper, or Scissors.")
        continue

    # Computer choice
    computer_choice = random.choice(["rock", "paper", "scissors"])

    print(f"\nYou chose: {user_choice.capitalize()}")
    print(f"Computer chose: {computer_choice.capitalize()}")

    # Game logic
    if user_choice == computer_choice:
        print("It's a Tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("You Win!")
        user_score += 1
    else:
        print("Computer Wins!")
        computer_score += 1

    # Display scores
    print("\nScore Board")
    print(f"You: {user_score}")
    print(f"Computer: {computer_score}")

    # Play again
    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("\nFinal Scores")
        print(f"You: {user_score}")
        print(f"Computer: {computer_score}")
        print("Thanks for playing!")
        break