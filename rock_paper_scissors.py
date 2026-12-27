import random  # lets the computer make a random choice

choices = ["rock", "paper", "scissors"]

# what each choice defeats
beats = {"rock": "scissors", "paper": "rock", "scissors": "paper"}

your_score = 0
computer_score = 0

print("Welcome to Rock, Paper, Scissors!")

while True:  # keep playing until you quit
    you = input("\nType rock, paper, scissors (or quit): ").lower().strip()

    if you == "quit":
        break  # leave the loop

    if you not in choices:
        print("That is not a valid choice. Try again.")
        continue  # go back to the top of the loop

    computer = random.choice(choices)
    print("Computer chose:", computer)

    if you == computer:
        print("It's a tie!")
    elif beats[you] == computer:
        print("You win this round!")
        your_score += 1  # add 1 to your score
    else:
        print("Computer wins this round!")
        computer_score += 1

    print("Score - You:", your_score, "Computer:", computer_score)

print("\nThanks for playing!")
print("Final score - You:", your_score, "Computer:", computer_score)