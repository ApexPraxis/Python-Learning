#Question: print the table of a number given by user from 1 to 10 
num = int(input("Enter the number you want to multiply:\n"))

for i in range(1,11):
    multiple = num * i
    print(f"{num} x {i} = {multiple}")