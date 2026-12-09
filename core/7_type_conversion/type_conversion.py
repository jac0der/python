'''
    Exploring type conversion in python.

    @datetime:: September 06, 2025 8:07 am (UTC-5)
    @author:: jac0der
'''

# implicit type conversion

#*** 1 => int automatic converted to float during addition
bill_amount = 145.47
tip = 5

total = bill_amount + tip       # tip (int) is automatically converted to float
print(total)        # 150.47
print(type(total))  # <class 'float'>


#*** 2 => int automatically converted to float during multiplication
persons = 25
cost_per_person = 3.67

product = persons * cost_per_person     # persons (int) is automatically converted to float
print(product)          # 91.75
print(type(product))    # <class 'float'>



#*** 3 => implicit type conversion for integer division - integer division gives float
fruits = 14
children = 7

portions = fruits / children # result portions is automatically converted into float by python
print(portions)         # 2.0
print(type(portions))   # <class 'float'>

# Notice that even though 14 divided by 7
# produces a whole number, Python's / operator returns a float.



#*** 4 => Explicit conversion from int to float (without data loss)
age = 25
age_float = float(age)

print(age_float)         # 25.0
print(type(age_float))   # <class 'float'>


#*** 5 => Explicit conversion from float to int (without data loss)
price = 150.0

price_int = int(price)

print(price_int)         # 150
print(type(price_int))   # <class 'int'>



#*** 6 => Explicit conversion with data loss
#*** Converting float to int causes loss of decimal information
product_price = 145.99

price_int = int(product_price)

print(price_int)         # 145
print(type(price_int))   # <class 'int'>

# Data loss
# The .99 portion is discarded.


#*** 7 => cast user inpput to perform arithmetic operations

floors = input('Enter number of floors: ')
buildings = input('Enter building amount: ')

total_floors = int(floors) * int(buildings)

print(total_floors)         # 8
print(type(total_floors))   # <class 'int'>
