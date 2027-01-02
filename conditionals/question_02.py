#accept the genders from the user and greet them
gen = input("please enter your gender as character (M or F) :\n")
if gen == "M" or gen =="m":
    print("Good morning sir")
elif gen== "F" or gen =="f":
    print("Good morning ma'am")
else:
    print("Sorry, error in input")