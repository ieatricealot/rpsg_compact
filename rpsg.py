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