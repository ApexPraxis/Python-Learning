#i am learning how to use if else in this
a = 13
if a >10:
    print("a is greater than 10")
    #here the code works because there are 5 spaces after the if statement and the print statement is
    #  indented to show that it is part of the if block
    #but the below code doesnt work
# if a > 10:
# print("a is greater than 10")
#the above code will give an indentation error because the print statement is
#  not indented to show that it is part of the if block

#now using if else statement
if a > 10:
    print("a is greater than 10")
else:
    print("a is less than or equal to 10")
    #this will print "a is greater than 10" because the value of a is 13 which is greater than 10
    #so, if the condition is true, the code inside the if block will execute and
    #  the code inside the else block will be skipped