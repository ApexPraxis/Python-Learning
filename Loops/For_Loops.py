# a = range(1,21,1)

for i in range(1,21,1):
    print(i)

#the similar result can be shown from below code too:

for i in range(21):
    print(i)
#the only difference between both is that the below one takes 0 as a star
#because in python the for loop gives 0 as default value for start and
#the stop should be determined by us like the code in the second example

#REVERSE LOOP
#when you don't add the steps value like:
#for i in range(16,1), the loop usually doesn't work because the default value for steps in python
#is set as +1 so whenever trying to use reverse for loop, following method can be done

for i in range (16,0,-1):
    print(i)