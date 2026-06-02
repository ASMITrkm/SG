'''Rock-Paper-Scissors Game
 Input from user.
 Random choice for computer.
 Use conditions to determine winner or draw.'''

import random
def rps(user_choice):
    choices=['rock','paper','scissors']
    computer_choice=random.choice(choices)
    print(f"Computer chose:{computer_choice}")
    
    if user_choice==computer_choice:
        return "It's a draw!"
    elif (user_choice=='rock' and computer_choice=='scissors') or (user_choice=='paper' and computer_choice=='rock') or(user_choice=='scissors' and computer_choice=='paper'):
        return "You win!"
    else:
        return "Computer wins!"
    
user=input("Enter your choice (rock, paper, scissors):").lower()
print(rps(user))    