print("----------------------------------MASTERMIND-----------------------------------")
print("Try to guess the code in as few trys as possible.")
print('Colours are blue(B), red(R), green(G), yellow(Y).')
print('rules: must type colours in caps, only type 4 letters per try, and only use giving colours')
import random
#these four secetions of code choose the random colours
secretColour1 = random.randint(1,4)
if secretColour1== 1:
    secretColour1= 'R'
elif secretColour1== 2:
    secretColour1= 'G'
elif secretColour1== 3:
    secretColour1= "Y"
else:
    secretColour1= 'B'
secretColour2 = random.randint(1,4)
if secretColour2==1:
    secretColour2= 'R'
elif secretColour2==2:
    secretColour2== 'G'
elif secretColour2==3:
    secretColour2= 'Y'
else:
    secretColour2= 'B'
secretColour3 = random.randint(1,4)
if secretColour3==1:
    secretColour3= 'R'
elif secretColour3==2:
    secretColour3== 'G'
elif secretColour3==3:
    secretColour3= 'Y'
else:
    secretColour3= 'B'
secretColour4 = random.randint(1,4)
if secretColour4==1:
    secretColour4= 'R'
elif secretColour4==2:
    secretColour4== 'G'
elif secretColour4==3:
    secretColour4= 'Y'
else:
    secretColour4= 'B'
correctanswer = (secretColour1 + secretColour2 + secretColour3 + secretColour4)
#correct answer is all four letter added together
answer=False
while answer==False:
    #a while loop continues to check the input until the word is correct
    print("Please guess the code")
    guess = input()
    #input the guess code
    correctletter= 0
    wrongspot=''
    guessspot=''
    incorrectletter= 0
    #I set the correct letter and incorrect letter
    if guess==correctanswer:
        print("Congradulations!That is correct")
        answer=True
        print("the code is", (correctanswer)) 
        #if your answer is correct than congrats
    else:
        for i in range(0,4):
            #if not i use a for loop to set i as four different numbers, it also represents the four letters
            if guess[i]==correctanswer[i]:
            #if one of your input letters are correct correctletter + 1
                correctletter= correctletter+1
            else:
                wrongspot= wrongspot+correctanswer[i]
                #else it has to be wrong so wrongspot + the answer letter
                wrongspot = guessspot+guess[i]
                #guess will add itself
        for j in range(0, len(guessspot)):
            for k in range(0, len(wrongspot)):
                #use another for loop to set the range of wrongspot and guessspot
                if guessspot[j]== wrongspot[k]:
                    incorrectletter = incorrectletter+1
                    break
                #if wrongspot is guessspot than incorret letter +1
        else:
            print(str(correctletter),'correct, and',str(incorrectletter),'of the correct colours in the wrong spots')

