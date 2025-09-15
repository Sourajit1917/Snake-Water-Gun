
# RULES:
# Snake 🐍 drinks Water 💧 → Snake wins
# Water 💧 douses Gun 🔫 → Water wins
# Gun 🔫 kills Snake 🐍 → Gun wins
# If both pick the same, it’s a draw!

import random
print("Press s or S for Snake")
print("Press w or W for Water")
print("Press g or G for Gun")
print("Press q or Q to Quit the game")
computer=random.choice([1,-1,0])  #So the computer can choose the options randomly
your_choice=(input("Enter your choice:")).lower()  #no matter what(lowercase or uppercase)the user give input,it will automatically convert it to lowercase.
yourDict={"s":1,"w":-1,"g":0}
revDict={1:"Snake",-1:"Water",0:"Gun"}
if(your_choice=="q"):
    print("Thanks for playing!!!")
else:
    if(your_choice not in yourDict):
        print("Invalid entry.Please try from the above three options.")
    else: 
        your=yourDict[your_choice]
        if(computer==your):
            print(f"The computer chose {revDict[computer]} and you chose {revDict[your]}") 
            print("Draw")
        else:
            if(computer==1 and your==-1):
                print(f"The computer chose {revDict[computer]} and you chose {revDict[your]}")
                print("You Lose")
            elif(computer==1 and your==0):
                print(f"The computer chose {revDict[computer]} and you chose {revDict[your]}")
                print("You Win!!")
            elif(computer==-1 and your==0):
                print(f"The computer chose {revDict[computer]} and you chose {revDict[your]}")
                print("You Lose")
            elif(computer==-1 and your==1):
                print(f"The computer chose {revDict[computer]} and you chose {revDict[your]}")
                print("You Win!!")
            elif(computer==0 and your==1):
                print(f"The computer chose {revDict[computer]} and you chose {revDict[your]}") 
                print("You Lose")
            elif(computer==0 and your==-1):
                print(f"The computer chose {revDict[computer]} and you chose {revDict[your]}") 
                print("You Win!!")
            
        

        
