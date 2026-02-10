import random

def gameWin(comp,you):
    if comp == you:
        retrun None
    elif comp == 's':
        if you=='w':
            retrun False
        elif comp=='g':
            retrun True
    elif comp =='w':
        if you=='g':
            retrun False
        elif you=='s':
            retrun True 
    elif comp =='g':
        if you=='s':
            retrun Flase 
        elif you=='w':
            retrun True

print("comp trun: Snake(s) Water(w) or Gun(g)?") 
randNo = random.randint(1,3)
if randNo == 1:
    comp = 's'
elif randNo == 2:
    comp = 'w'
elif randNo == 3:
    comp = 'g'

    you = input ("Your Trun: Snake(S) Water(W) or Gun(g)?")
    a = gameWin(comp, you)
    if a == None:
        print("The game is tie!")
    elif a: 
        print ("You Win!")
    else:
        print("You Lose!")   

