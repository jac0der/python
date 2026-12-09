'''
    different datatypes allow different operations
    or actions to be done on those objects. Here
    I explore a few operations posible on certain types.

    @datetime:: December 08, 2026 10:27 pm (UTC-5)
    @author:: jac0der
'''


#*** 1 => find length of a string
country = "jamaica is the best country. One love jamaica."
print(f'length of string is:  {len(country)}')


#*** 2 => how many times a string occurs in a string
print(f'occurrence in string: {country.count('jamaica')}')


#*** 3 => check if a sting ends with a string
print(f'string ends with: {country.endswith('jamaica.')}')
