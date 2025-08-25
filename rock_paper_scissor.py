import random 
choices = ["rock" , "paper" , "scissor"]
comp = random.choice(choices)
score1 = 0
score2 = 0
while True:
    choice = input("Enter rock,paper or scissor : ")
    if choice in choices:
        print(f"you choosed {choice} . ")
        print(f"computer choosed {comp} . ")
        if choice == "rock" and comp == "scissor":
            print("you won . ")
            score1+=1
            print(f"your score : {score1} ,computer score : {score2}  . ")
        elif choice == "paper" and comp == "rock":
            print("you won . ")
            score1+=1
            print(f"your score ; {score1} , computer score : {score2}  . ")
        elif choice == "scissor" and comp == "paper":
            print("you won . ")
            score1+=1
            print(f"your score ; {score1} , computer score : {score2} ")
        elif choice == comp:
            print("its a draw . ")
        
        else:
            print("computer won . ")
            score2 += 1
            print(f"computer score : {score2} , your score : {score1}")
        a = input("wanna play again (y/n) : ")
        if a=="y":
            pass
        elif a=="n":
            break

    else:
        print("please enter from the choices. ")