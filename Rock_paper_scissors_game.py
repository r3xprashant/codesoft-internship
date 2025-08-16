import random
level=1
max_level=5
while level<=max_level:
    print(f"Level: {level}")
    wins=0
    loses=0
    for r in range(1,3):
        user_input=int(input("1.Rock\n2.Paper\n3.Scissor\nchoose any one: "))
        element=["Rock","Paper","Scissor"]
        computer_selection=random.choice(element)
        print("Computer's choice: ",computer_selection)
        if(user_input==1):
            print("Your Choice: Rock")
            if(computer_selection=="Rock"):
                print("It's a tie")
            elif(computer_selection=="Paper"):
                print("Loses")
                loses+=1
            elif(computer_selection=="Scissor"):
                print("Wins")
                wins+=1
        elif(user_input==2):
            print("Your Choice: Paper")
            if(computer_selection=="Paper"):
                print("It's a tie")
            elif(computer_selection=="Scissor"):
                print("Loses")
                loses+=1
            elif(computer_selection=="Rock"):
                print("Wins")
                wins+=1
        elif(user_input==3):
            print("Your Choice: Scissor")
            if(computer_selection=="Scissor"):
                print("It's a tie")
            elif(computer_selection=="Rock"):
                print("Loses")
                loses+=1
            elif(computer_selection=="Paper"):
                print("Wins")
                wins+=1
    if(wins>loses):
        print("Your level up")
        level+=1
    elif(wins<loses):
        print("You fail the level")
        break
    else:
        print("Level tie")
        break
