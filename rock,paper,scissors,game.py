import random
rock = ('''""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""''')
paper = ('''"""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""''')
scissors = ('''"""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""''')
game_images = [rock, paper, scissors]
print("Welcome to Rock, Paper, Scissors Game.")
user_choice = int(input("What do you choose? type 0 for rock, 1 for paper, & 2 for scissors:\n"))
if user_choice >=0 or user_choice <= 2:
    print(game_images[user_choice])
computer_choice = random.randint(0,2)
print(f"Computer choose: {computer_choice}")
print(game_images[computer_choice])
if user_choice < 0 or user_choice > 2:
    print("GAME OVER!! YOU ENTERED INVALID NUMBER!")
elif user_choice == 0 and computer_choice == 2:
    print("YOU WIN!")
elif user_choice == 2 and computer_choice == 0:
    print("YOU LOSE!")
elif user_choice > computer_choice:
    print("YOU WIN!")
elif computer_choice > user_choice:
    print("YOU LOSE!")
else:
    print("IT'S A TIE!")