#accept name and age from the user and verify if they are a valid voter or not according to the age they entered
name = input("Please enter your name:\n")
age = int(input("Please enter your age:\n"))

if age >= 18:
    print(f"Hey {name} you are a valid voter")
elif age < 18:
    print(f"Hey {name} you are not a valid voter")
else:
    print(f"sorry {name} you entered wrong input")