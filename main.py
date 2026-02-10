import random
computer = random.choice([-1,0,1])

yourstr = input("Enter Your choice : ")
youDict = {"s" : 1, "w" : -1, "g" : 0}
reverseDict = {1 : "Snake", -1 :"Water", 0: "Gun"}

you = youDict[yourstr]
print(f"you choose {reverseDict[you]}\ncomputer choose {reverseDict[computer]}")
if(computer == you):
    print("It is a Draw")
elif(computer == -1 and you == 1):
    print("You Win!")
elif(computer == -1 and you == 0 ):
    print("You Lose")
elif(computer == 1 and you == -1):
    print("You Lose")
elif(computer == 1 and you == 0):
    print("You Win!")
elif(computer == 0 and you == -1):
    print("You Win")
elif(computer == 0 and you == 1):
    print("You Lose")  
else:
    print("Something Went Wrong!")                   