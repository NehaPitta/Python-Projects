name=input("Type your name: ")
print("welcome",name, "to this adventure ")

answer = input("You are on a dirt road. The road has ended.You have to choose left or right. Which way would you choose? ").lower()


if answer == "left":
    answer=input("On left hand side there is a lake and a pathway. Where would you go? Want to swim or go for a walk? Type lake or pathway").lower()
    if answer == "lake":
        print("You swam across an alligator. You got eaten. You lose the game. Better luck next time ")
    elif answer == "pathway":
        print("You have walked for too long. you are out of water. You lose. Better luck next time") 
    else:
        print("Invalid option. You loose the game. Better luck next time")

elif answer == "right":
    answer=input("On the right hand side there is a big house. There is nobody in there. Would you choose to go inside? Type yes or no ").lower()
    if answer == "yes":
        print("Congralutions! You have discovered treasure indide the house. You win the game.")
    elif answer == "no":
        print("You have nowhere else to go. You lose. Better luck next time")
    else:
        print("Invalid option. You loose the game. Better luck next time")       
else:
    print("Invalid option. You loose the game. Better luck next time")
    print("Thank You for trying ",name)