#Variables

First_name='Mohan'
Last_name='Yandapalli'
country='India'
Age=20
is_married=False
Skills=['JS','Python','HTML','React']
info = {
    'First_name':'Mohan',
    'Last_name':'Yandapalli',
    'country':'India',
}

#printing the values stored in the variables

print('first_name: ',First_name)
print('first_name_length: ',len(First_name))
print('last_name: ',Last_name)
print('last_name_length: ',len(Last_name))
print('Country: ', country)
print('Age: ', Age)
print('Married: ', is_married)
print('Skills: ', Skills)
print('Person information: ', info)

print(First_name, Last_name, country, Age, is_married)


# Printing out types
print(type('Mohan'))          # str
print(type(First_name))          # str
print(type(Age))                  # int
print(type(3.14))                # float
print(type(1 + 1j))              # complex
print(type(True))                # bool
print(type([1, 2, 3, 4]))        # list
print(type({'name':'Mohan'})) # dict
print(type((1,2)))               # tuple
print(type(zip([1,2],[3,4])))    # zip


# int to float
num_int = 23
print('num_int',num_int)         
num_float = float(num_int)
print('num_float:', num_float)   

# float to int
pi = 3.14
print(int(pi))             

# int to str
num_int = 23
print(num_int)                  
num_str = str(num_int)
print(num_str)                  

# str to int or float
num_str = '23.6'
num_float = float(num_str)  # Convert the string to a float first
num_int = int(num_float)    # Then convert the float to an integer
#print('num_int', int(num_str))      # 23
print('num_float', float(num_str))  # 23.6
num_int = int(num_float)
print('num_int', int(num_int))      # 23

# str to list
First_name = 'Mohan'
print(First_name)               # 'Mohan'
first_name_to_list = list(First_name)
print(first_name_to_list)            # ['M', 'o', 'h', 'a', 'n']