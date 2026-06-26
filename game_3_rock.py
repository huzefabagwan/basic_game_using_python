import random 


# choice = [1 , 2 , 3 ]
is_true = True 
while is_true : 
    print("\n1 for rock \n2 or paper\n3 for seasor \n0 for exit ")
    
    pc_choice = random.randint(1,3)
    user_choice =int ( input("enter your choice = "))
    if user_choice == 0 :
       is_true = False
    elif user_choice == pc_choice :
       print("match is tia")
    elif user_choice == 1:
        if pc_choice == 2:
            print("rock brack a saesor")
        else:
         print("try again")    
    elif user_choice == 3 :
         if  pc_choice == 2 :       
           print("SEASOR CUT THE PAPPER ")
         else:
            print("try again")    
    elif user_choice == 2:
        if pc_choice == 1:
            print("paper cauh the rock")
        else:
         print("try again")    
    else :        
       print("enter vali choice")     