import random
for i in range(6):
    num = random.randint(1,3)
    if num== 1:
        computer="paper"
    elif num== 2:
        computer="scissor"
    elif num==3:
        computer="rock"
    UserChoice= input("What would you like to chose the hardest rock in all the land or the most flexible paper in all the world or the sharpest scissore in the classroom ")
    print("computer says",computer)
    if computer== UserChoice: 
        print ("OOOH a draw you both failed so therefore i tie you togtehr with tape ")
    elif computer=="paper"and UserChoice=="rock":
        print("T T Tt t t Seriously you should of weilded the might scissor clearly your not sharp")
    elif computer=="paper"and UserChoice=="scissor":
        print("walking out the battle scissored")
    elif computer=="rock"and UserChoice=="paper":
        print("Suffocated by the strechiest paper in the world fool")
    elif computer=="rock"and UserChoice=="scissor":
        print("OOF scissor has no dents but has been yeeted out the atmosphere")
    elif computer=="scissor"and UserChoice=="paper":
        print("U just got scissored obvously the scissor wernt blunt")
    elif computer=="scissor"and UserChoice=="rock":
        print("And scissor gets sent to the opposite side of the world")