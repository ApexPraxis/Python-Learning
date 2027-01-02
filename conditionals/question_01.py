#Accept two numbers from the user and display the largest number.
num1 = int(input("Enter the first number: \n"))
num2 = int(input("Enter the second number: \n"))
if num1 > num2:
    print(f"the largest number here is the first number that is {num1}\n")
elif num1 < num2:
    print(f"the largest number here is second number that is {num2}\n")
elif num1 == num2:
    print(f"both the numbers are equal\n")
else:
    print("error, sorry!\n")
    