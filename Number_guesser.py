'idea is a number guessing game where the system chooses a number and the user has to guess it'
import random
def Number_Guess():
    
    Comp_Num = random.randint(0,100)

    User_Num = int(input("I have got a number between 1 and 100, try to guess it!! "))
    i = 1
    
    while i > 0:
       
        
        if i >= 2:
            User_Num = int(input("your number was wrong, try again!! \n"))
            
        if User_Num == Comp_Num:
            print("You guessed correctly")
            i = 0
            Again = input("Do you want to play again? (yes/no) ").lower()
            if Again == "yes":
                Number_Guess()
                            
            elif Again == "no":
                print("Thanks for playing!! ")
                return 
            
        Lower_Close = Comp_Num - User_Num
        Upper_Close = User_Num - Comp_Num
        
        if User_Num > Comp_Num:
            print("your number is too high!! ")
            i = i+1
            if Upper_Close <= 5:
                print("The number is slightly lower")
                
        if User_Num < Comp_Num:
            print("your number is too low!! ")
            i = i+1
            if Lower_Close <= 5:
                print("The number is slightly higher")
        
Number_Guess()
