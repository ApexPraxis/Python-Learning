#the data types can be converted from one type to another using the built-in functions in python.
#  The following are the built-in functions used for type conversion in python:
# int() - converts a value to an integer
# float() - converts a value to a floating-point number
# str() - converts a value to a string

a = 6
# print(type(a)) # this will print <class 'int'>
a = float(a)
print(type(a)) # this will print <class 'float'>

num_int = 10      # int
num_float = 2.5   # float

# Python automatically converts num_int to 10.0 (float) : implicit type conversion
result = num_int + num_float 

print(result)        # Output: 12.5
print(type(result))  # Output: <class 'float'>

age_str = "25"    # str
years = 5         # int

# Manually convert string to int before adding : explicit type conversion
total_age = int(age_str) + years 

print(total_age)        # Output: 30
print(type(total_age))  # Output: <class 'int'>

