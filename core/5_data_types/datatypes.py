"""
    Exploring python data types

    @datetime:: December 5, 2026 6:17 pm (UTC-5)
    @author:: jac0der
"""
# type categories acronym -> DBNSS

#*** 1 => exploring the Dictionary/Mapping Data Type

# assign the dictionary type class dict()
language_count = dict()

language_count['python'] = 54
language_count['c++'] = 142
language_count['c#'] = 200
language_count['rust'] = 31

print(language_count)
print(language_count['rust'])

# the get() method on dict() prints None if the key doesnt exist,
#preventing crashing.
print(language_count.get('rus'))


print()
#*** 2 => exploring Boolean Data Type
# class: bool()
isContinue=True
isRaning=False
print(isContinue,isRaning,sep=' ')


print()
#*** 3 => exploring Numeric Data Types

number = 20   # int()
cost = 10.15  # float())


print()
#*** 3 => exploring Sequence Data Types

#a. list
linux = list()
linux.append('fedora')
linux.append('ubuntu')
linux.append('arch')
print(linux)

#b. tuple - Create a new tuple using concatenation
days = tuple()

days = days + ("Monday",)
days = days + ("Tuesday",)
days = days + ("Wednesday",)

print(days)

# Use a list first, then convert to a tuple
days = []

days.append("Monday")
days.append("Tuesday")
days.append("Wednesday")

days = tuple(days)

print(days)


#c. string
name = 'Fan'
print(name)



print()
#*** 4 => exploring Set Data Types
cars = set()

cars.add('toyota')
cars.add('honda')
cars.add('jaguar')
print(cars)


