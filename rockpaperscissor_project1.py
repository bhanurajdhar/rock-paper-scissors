import random
rock='''🪨'''
paper='''📄 '''
scissor='''✂️
'''
game_images=[rock,paper,scissor]
user_choice=int(input("type o for rock,type 1 for paper,type 2 for scissor :"))
if user_choice>=3 or user_choice<0:
    print("you entered invalid input,you lose")
else:
    print(game_images[user_choice])
    computer_choice=random.randint(0,2)
    print("computer_choice :",computer_choice)
    print(game_images[computer_choice])
    if user_choice==computer_choice:
        print("draw")
    elif user_choice==0 and computer_choice==2:
        print("you win")
    elif user_choice==2 and computer_choice==0:
        print("you lose")
    elif user_choice>computer_choice:
        print("you win")
    elif computer_choice>user_choice:
        print("you lose")
