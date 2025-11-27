# # *Exercise 1: Rock-Paper-Scissors Game*

# # get_user_choice():
# # Prompt the user to enter "rock", "paper", or "scissors".
# # Validate the input and re-prompt until a valid option is provided.

# # get_computer_choice():
# # Randomly select "rock", "paper", or "scissors" for the computer.

# # determine_winner(user, computer):
# # Compare both choices and return "User", "Computer", or "Tie" based on the outcome.

# # play_game():
# # Manage the main game loop, including score tracking, round display, and file writing.

# # *Game Rules:*
# # * The game continues until either the user or computer reaches 5 points.
# # * After each round, display both choices, the winner of the round, and updated scores.
# # * Allow the user to exit the game at any time by typing "exit".


# # *File Handling:*
# # Save every round’s result in a file named rps_results.txt in the format:
# # User: rock | Computer: paper | Result: Computer Wins

# # After the final round, append a summary line such as:
# # Final Score → User: 3 | Computer: 5

# # *Error Handling:*
# # * Use try-except blocks to manage invalid user input and file write errors gracefully.
# # * If any issue occurs during file operations, display an appropriate message instead of crashing.

# # Menu Structure:
# # 1. Play Rock-Paper-Scissors
# # 2. View Game History
# # 3. Exit

# # *Option 1:* Start the game.
# # *Option 2:* Read and display the contents of rps_results.txt.
# # If the file does not exist or is empty, show a user-friendly message such as “No game history found.”
# # *Option 3:* Exit the program.
import random
def get_user_choice():
    while True:
        user_choice = input("Enter the choices ['Rock', 'Paper', 'Scissor'] or 'exit' to quit:").lower()
        if user_choice in ['rock', 'paper', 'scissor', 'exit']:
            return user_choice
        else:
            print("please enter a valid choice")


def computer_choice():
     return random.choice(['rock', 'paper', 'scissor'])


def determine_winner(user, computer):
    if computer == user:
        return "Tie"
    elif user == "scissor" and computer == "paper" or user ==" rock" and computer == "scissor" or user == "paper" and computer == "rock":
        return "user"
    else:
        return "computer"


def play_game():
    user_score = 0
    computer_score = 0
    try:
        with open("rps_results.txt", "a" ,encoding="utf-8") as file:
            while user_score <5 and computer_score <5:
                user = get_user_choice()
                computer = computer_choice()
                winner = determine_winner(user, computer)
                if user == "exit":
                   print("The game exited by user")
                   break
                if winner == "user":
                    user_score +=1
                    result="user wins"
                elif winner == 'computer':
                    computer_score +=1
                    result="computer wins"
                else:
                    result ="Tie"

                print(f"User:{user} | Computer: {computer} | Result: {result}")
                file.write(f"User:{user} | Computer: {computer} | Result: {result}\n")
            
            if user_score == 5 or computer_score == 5:
                print(f"Final Score → User: {user_score} | Computer: {computer_score}")
                file.write(f"Final Score → User: {user_score} | Computer: {computer_score}\n")
    except IOError:
        print("An error occured , while writing to the file")

def view_game_history():
    try:
        with open('rps_results.txt', 'r') as file:
            history =file.read()
            if  history:
                print(history)
            else:
                print("No game history  found")
    except FileNotFoundError:
        print("File not found.")

def main():
    while True:
        print("1. Play Rock-Paper-Scissors")
        print("2. View Game History")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")
        if choice == '1':
            play_game()
        elif choice == '2':
            view_game_history()
        elif choice == '3':
            print("exiting the game")
            break
        else:
            print("Invalid choice. Please try again.")

main()
        

# *Exercise 2: Number Guessing Game*

# *choose_difficulty():*
# Display a difficulty menu and return the corresponding range and maximum attempts:
# 1. Easy   (1–10)
# 2. Medium (1–50)
# 3. Hard   (1–100)
# *generate_number(limit):*
# Generate and return a random number based on the chosen range.

# *play_guessing_game():*
# Implement the game logic where the user makes guesses and receives hints such as "Too high!" or "Too low!".

# *save_result_to_file(difficulty, attempts, result):*
# Record the game outcome in a file named guess_results.txt.

# *Game Rules:*
# * The user has a limited number of attempts based on the selected difficulty level.
# * If the guess is correct, display a success message showing the number of attempts used.
# * If all attempts are used, reveal the correct answer.

# *Error Handling:*
# * Use try-except blocks to manage invalid inputs (e.g., non-numeric entries).
# * Handle any file read/write errors gracefully.

# *File Handling:*
# Save each game’s result in guess_results.txt in the format:
# Difficulty: Medium | Attempts: 4 | Result: Win

# Ensure data is appended without overwriting previous results.
# *Menu Structure:*
# 1. Play Number Guessing Game
# 2. View Game History
# 3. Exit
# *Option 1:* Start the guessing game.
# *Option 2:* Display the contents of guess_results.txt.
# If no history file exists, show “No previous records found.”
# *Option 3:* Exit the program.


import random   
def choose_difficulty():
    print("Choose Difficulty Level:")
    print("1. Easy (1-10)")
    print("2. Medium (1-50)")
    print("3. Hard (1-100)")
    while True:
        choice = input("Enter your choice (1-3): ")
        if choice == '1':
            return 10, 5  
        elif choice == '2':
            return 50, 7
        elif choice == '3':
            return 100, 10
        else:
            print("Invalid choice. Please try again.")
def generate_number(limit):
    return random.randint(1, limit)
def play_guessing_game():
    limit, max_attempts = choose_difficulty()
    number_to_guess = generate_number(limit)
    difficulty={10:"Easy",50:"Medium",100:'hard'}[limit]
    attempts = 0
    while attempts < max_attempts:
        try:
            guess = int(input(f"Guess a number between 1 and {limit}: "))
            attempts += 1
            if guess < number_to_guess:
                print("Too low!")
            elif guess > number_to_guess:
                print("Too high!")
            else:
                print(f"Congratulations! You've guessed the number in {attempts} attempts.")
                save_result_to_file(difficulty, attempts, "Win")
                return
        except ValueError:
            print("Invalid input! .")
    print(f"Sorry, you've used all your attempts. The correct number was {number_to_guess}.")
    save_result_to_file(difficulty, attempts, "loss")

def save_result_to_file(difficulty, attempts, result):
    try:
        with open("guess_results.txt", "a") as file:
            file.write(f"Difficulty: {difficulty} | Attempts: {attempts} | Result: {result}\n")
    except IOError:
        print("An error occurred while writing to the file.")
def view_game_history():
    try:
        with open('guess_results.txt', 'r') as file:
            history = file.read()
            if history:
                print(history)
            else:
                print("No previous records found.")
    except FileNotFoundError:
        print("No previous records found.")
def main():
    while True:
        print("1. Play Number Guessing Game")
        print("2. View Game History")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")
        if choice == '1':
            play_guessing_game()
        elif choice == '2':
            view_game_history()
        elif choice == '3':
            print("Exiting the game.")
            break
        else:
            print("Invalid choice. Please try again.")
main()