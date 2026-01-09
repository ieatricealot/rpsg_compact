import random

selection = ("rock","paper", "scissors")

choice = input("rock paper scissors? (r, p, or s)")

cpc = random.choice(selection)
if  choice == "r" and cpc == "scissors":
    print("u win cpu choice is "+ cpc)
elif  choice == "p" and cpc == "rock":
    print("u win cpu choice is "+ cpc)
elif  choice == "s" and cpc == "paper":
    print("u win cpu choice is "+ cpc)
elif  choice == cpc:
    print("tie")
else:
    print("u lose cpu choice is "+ cpc)
    input("i'll give you a second chance...")
    cpctwo = random.choice(selection)
    choicetwo = input("r, p, or s... this is your last chance...")
    if  choice == "r" and cpctwo == "scissors":
        print("FINALLY you win cpu choice is "+ cpctwo)
    elif  choice == "p" and cpctwo == "rock":
        print("FINALLY you win cpu choice is "+ cpctwo)
    elif  choice == "s" and cpctwo == "paper":
        print("FINALLY you win cpu choice is "+ cpctwo)
    elif  choice == cpctwo:
        print("tie")
    else:
        print("bruh how did you lose again... the cpu choice is "+ cpctwo)
        

