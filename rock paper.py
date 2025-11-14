import random

choices=[ "rock","paper","scissors"]

user_score=0
computer_score=0

while True:
    user_choice=input("Enter your choice",choices).lower()
    if user_choice not in choices:
        print("invalid choice ! please choose ",choices)
        continue

    computer_choice=random.choice(choices)

    if user_choice==computer_choice:
        print("its a tie")
    
    elif user_choice=="rock" and computer_choice=="scissors":
        print("rock beats scissors: ")
    
    elif user_choice=="scisors" and computer_choice=="paper":
        print("scissors cut paper")
    
    elif user_choice=="paper" and computer_choice=="rock":
        print("paper covers rock ")
    
    print("user win this round ")
    print("")

    user_score+=1
    else:   
    print("Computer won this round ")
    computer_score+=1

    print(f"score: you={user_score} | computer ={computer_score}")

    play_again=input("do you want to play again? (yes/no):").lower()
    if play_again!="yes":
        break