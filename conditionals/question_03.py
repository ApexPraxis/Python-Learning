#accept an integer from the user and identify whether it is an even or odd number
num = int(input("Please enter a number: \n"))
if num%2 == 0:
    print(f"the number {num} is an even number")
elif num%2 != 0:
    print(f"the number {num} is an odd number")
else:
    print("the input is wrong, error!")