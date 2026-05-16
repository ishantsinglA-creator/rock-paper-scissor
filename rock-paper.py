import random
print("Welcome to the Rock, Paper, Scissors Game!")
user_wins=0
computer_wins=0
time_played=0
while True:
    user_input=int(input("-----1 for rock---,---2 for scissors---,---3 for paper---and---4 for to exit:----- enter your choice:"))
    if user_input==4:
        print("-------------------- RESULT --------------------------")
        print("U have played this game",time_played,"times")
        print("final result","user_win: ",user_wins,"  ""computer_win: ",computer_wins)
        print("-------------------- THANK U -------------------------")
        break
    if user_input>4 or user_input<1:
        print("invalid input try again")
        continue
    computer_input=random.randint(1,3)
    if user_input==1 and computer_input==2:
        print("user wins")
        time_played+=1
        user_wins+=1
    elif user_input==1 and computer_input==3:
        print("computer wins")
        time_played+=1
        computer_wins+=1
    elif user_input==2 and computer_input==1:
        print("computer_wins")
        time_played+=1
        computer_wins+=1
    elif user_input==2 and computer_wins==3:
        print("user wins")
        time_played+=1
        user_wins+=1
    elif user_input==3 and computer_input==1:
        print("user wins")
        time_played+=1
        user_wins+=1
    elif user_input==3 and computer_input==2:
        print("computer wins")
        time_played+=1 
        computer_wins+=1
    else:
        print("its a tie")
        time_played+=1 

