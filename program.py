def again(a):
    again=input("Do you want to play again??")
    if again=="no":
        a=False
    elif again=="yes":
        print("\n")
        
    



import art
def game():
    print(art.logo)
    a=True
    while a==True:
        print("Welcome to the treasure island game!!")
        print("You wake up alone in the forest the last thing you remember was\n")
        print("someone hitting at the back of your head\n")
        print("as you start wandering across the forst you encounter a ancient temple\n")
        print("At the temple entrance you notice that there is the main entrance or the secret passage\nwhat do you choose")
        choice1=input("main entrance or secret passage ?? ")
        if choice1=="main entrance":
            print("as you go through the main entrance\nyou are crushed by a boulder trap\n you die")
            again(a)
        elif choice1=="secret passage":
            print("As you enter though the secret passage you encounter a fork in path\n")
            choice2=input("left or right?? ")
            if choice2=="left":
                print("As you choose the left path you notice there is no light\n")
                print("you try to walk forward slowly but you fall into the snake pit \n YOU DIE")
                again(a)
            elif choice2=="right":
                print("you encounter a riddle")
                print("I take kings and beggars, come for all without a sound — I end every story, yet I have no name.")
                answer=input("What am i ")
                if answer=="death":
                    print("You found the hidden treasure")
                else:
                    print("suddely grounfd beneath you collapses You fall to death")
                    again(a)
            else:
                print("invalid input")
        else:
            print("invalid input")


game()