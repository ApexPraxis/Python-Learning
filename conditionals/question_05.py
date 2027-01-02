#Accept a year from the user and check if it is a leap year or not
year = int(input("Please enter the year you want:\n"))

if year%100 ==0 and year%400 == 0:
    print(f"the year {year} is a leap year")
elif year%100 !=0 and year%4 ==0:
    print(f"the year {year} is a leap year")
else:
    print(f"the year {year} is a normal year")
