#now learning how to use elif statement
#let's now take the input from the user and run the code:
money = int(input("How much do you have?\n"))
if money > 30:
    print("buy a chocobar\n")
elif money >= 20 and money <=30 :
    print("buy a candy\n")
else:
    print("buy a chocolate\n")
#In Python, if, elif, and else control the flow of your program by executing different
#  blocks of code based on whether specific conditions evaluate to True or False.
# Python checks these conditions sequentially from top to bottom and executes only 
# the first block whose condition is True, skipping the rest.
                  