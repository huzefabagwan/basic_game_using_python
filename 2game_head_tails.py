


import random 
if_true = "head"
b = "tails"
choice = [1 , 2]
it_true = True 
while it_true : 
    print("\n1 for head\n2 for tails \n0 for exit")
    pc_choice = random.choice(choice)
    user_input = int(input("enter your choice :- "))
    if user_input == 0 :
         it_true = False
    elif user_input == pc_choice :
       print("match is tia")
    elif user_input == if_true:
        print("you win ")
    else:
        print("you lose the match")
