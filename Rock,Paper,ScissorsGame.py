"""
#WORKFLOW
1.Take input from the user.
2.Consider the computer's choice(Computer will choose randomly from given options.)
3.Print the result.


#Cases
#ROCK
Rock - Rock = Tie
Rock - Paper = Paper wins
Rock - Scissors = Rock wins

#PAPER
Paper - Paper = Tie
Paper - Rock = Paper wins
Paper - Scissors = Scissors wins

#SCISSORS
Scissors  - Scissors = Tie
Scissors  - Paper = Scissors wins
Scissors  - Rock = Rock wins

"""
import random
choices=['Rock','Paper','Scissors']
userchoice=input("Enter your move(Rock,Paper,Scissors):").title()
computerchoice=random.choice(choices)

print(f"User's Choice = {userchoice}, Computer's Choice ={computerchoice}")
if userchoice == computerchoice:
    print("Both moves are same.Match TIE!")
elif userchoice== "Rock":
    if computerchoice=="Paper":
        print("Paper covers Rock = Computer WINS! ")
    else:
        print("Rock smashes Scissors = You WON!")
elif userchoice== "Paper":
    if computerchoice=="Rock":
        print("Paper covers Rock = You WON!")
    else:
        print("Scissors cut the Paper= Computer WINS!")
elif userchoice == "Scissors":
    if computerchoice=="Paper":
        print("Scissors cut the Paper= You WON!")
    else:
        print("Rock smashes Scissors = Computer WINS!")
else:
    print("Invalid input.Please enter Rock,Paper or Scissors.")


