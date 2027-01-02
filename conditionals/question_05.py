#Accept a year from the user and check if it is a leap year or not
year = int(input("Please enter the year you want:\n"))
if year%4 ==0:
    print(f"The year {year} was a leap year")
elif year%4 !=0:
    print(f"the year {year} was not a leap year")
elif year%4 == 0 and year%100 == 0 and year%400 != 0:
    print(f"the year {year} was not a leap year")
else:
    print("sorry there was an error!")