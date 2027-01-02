#Accept the temparature of user's surrounding as an input and determine the condition using elif multiple times
temp = int(input("Enter your surrounding's temparature in degree celcius as a number:\n"))
if temp <= 0:
    print(f"The temparature of your surrounding is Freezing cold")
elif temp > 0 and temp <= 10:
    print(f"The temparature of your surrounding is Very cold")
elif temp > 10 and temp <= 20:
    print(f"The temparature of your surrounding is Cold")
elif temp > 20 and temp <= 30:
    print(f"The temparature of your surrounding is Pleasant")
elif temp > 30 and temp <= 40:
    print(f"The temparature of your surrounding is Hot")
elif temp >= 40:
    print(f"The temparature of your surrounding is Very Hot")
else:
    print("Sorry, there was an error!")
    
    
