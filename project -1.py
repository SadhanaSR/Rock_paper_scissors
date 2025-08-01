
import random
comp_choice=random.randint(0,2)
print(comp_choice)
user_choice=int(input("Enter a number (0==rock,1==paper, 2==scissors):"))
if user_choice==comp_choice:
    print("It is a tie!")

elif (user_choice==0 and comp_choice==2) or (user_choice==1 and comp_choice==0) or (user_choice==2 and comp_choice==1):
    print("User wins!")

else:
    print("Computer wins!")