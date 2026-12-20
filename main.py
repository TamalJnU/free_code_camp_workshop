# print('Hello')

#Lists
cities = ['New York', 'Prague', 'Vienna', 'Oxford']
# print(cities[0])
# print(cities[-1])

developer_name = 'Jessica'
# print(list(developer_name))
# print(len(cities))

programming_languages = ['Jave', 'Python', 'Rust', 'C++', 'C#']
programming_languages[2] = 'JavaScript'
# print(programming_languages)
del programming_languages[4]
# print(programming_languages)
# print('C++' in programming_languages)

developers = ['Rohim', 'Kolim', 'Jodu', [28, 'Kodu']]
# print(developers[3][1])

unpack_list = ['Pepe', 29, 'Developer', '$20000', 'month']
name, age, designation, *salary = unpack_list
# print(name, age, designation, salary)

number_slice = [1, 2, 3, 4, 5, 6, 7, 8]
# print(number_slice[1:9:2])

numbers = [1, 2, 3, 4]
numbers.append(5)
# print(numbers)

apend_list = [6, 7]
numbers.append(apend_list)
# print(numbers)

extend_list = ['one', 'two', 'three']
numbers.extend(extend_list)
# print(numbers)
numbers.insert(6, 8)
# print(numbers)

numbers.remove(5)
numbers.pop(4)
numbers.pop()
# print(numbers)
# numbers.clear()
# print(numbers)

sort_list = [55, 94, 67, 1, 3]
sort_list.sort()
sort_list_2 = [5, 94, 67, 1, 3, 22]

sorted_list = sorted(sort_list_2)
sorted_list.reverse()
# print(sort_list)
# print(sorted_list)
# print(numbers.index('one'))


#Tuples
my_tuple = ('Alice', 24, 'Rust Developer')
single_tuple = 5,
empty_tuple = ()
# print(my_tuple[2])

tuple_constructor = 'Henry'
# print(tuple(tuple_constructor))
# print('Alice' in my_tuple)

unpack_tuple = 'Solim', 35, 'Mistri' #() is optional
t_name, t_age, t_jab = unpack_tuple
one, two = 1, 2 #Simultaneous Assignment

def get_tuple():
    first = 10
    second = 20
    return first, second
# print(get_tuple())

slice_tuple = ('cake', 'pie', 'cookies', 'ice cream')
# print(slice_tuple[1:3])
# print((1, 5) < (2, 1))
# print((2, 5) > (1, 9))
# print((2, 5) == (2, 5))
# print((2, 5) > (2, 5, 9))

tuple_pl = ('Rust', 'Java', 'Python', 'C++', 'Rust')
# print(tuple_pl.count('Rust')) #if not found, will return 0
# print(tuple_pl.index('Java')) # can give start and stop .index('Java', 1, 4)

tuple_numbers = (13, 2, 78, 3, 45, 67, 18, 7)
# print(sorted(tuple_numbers))
# print(sorted(tuple_pl, key=len))
# print(sorted(tuple_pl, reverse=True))


#Loops
category_list = ['fruit', 'vegetable']
food_list = ['apple', 'banana', 'potato', 'sky']

# for t in 'test':
#     print(t)
# for c in category_list:
#     for f in food_list:
#         print(c, f)

guess = 0
secret_number = 3
# while guess != secret_number:
#     guess = int(input('Enter a guess from 0-5: '))
#     if guess != secret_number:
#         print('Wrong, Try again!')
# print('You guessed right!!')

for food in food_list:
    if food == 'banana':
        #break
        continue
    # print(food)

for i in food_list:
    for letter in i:
        if letter.lower() in 'aeiou':
            # print(f'{i} has vowel {letter}')
            break
    # else:
    #     print(f'{i} has no vowel')


#range()
for num in range(1, 8, 2): #only stop argument is required
    # print(num)
    pass
n = list(range(40, 0, -10))
# print(n)


#enumerate() & zip()
enu_languages = ['French', 'Spanish', 'English', 'Hindi']
enu_index = 0
# for en in enu_languages:
#     print(f'Index: {enu_index}, Language: {en}')
#     enu_index +=1

# print(list(enumerate(enu_languages)))
# for index, language in enumerate(enu_languages): #we can give start argument of index
#     print(f'{index} Index, Language {language}')

zip_developers = ['Naomi', 'Dario', 'Jessica', 'Tom']
zip_ids = [1, 2, 3, 4]
# print(list(zip(zip_developers, zip_ids)))

# for name, id in zip(zip_developers, zip_ids):
#     print(f'Name: {name}, ID: {id}')


#List comprehension
even_nums = []
for num in range(10):
    if num % 2 == 0:
        even_nums.append(num)
# print(even_nums)
ev_nms = [nm for nm in range(2, 21) if nm % 2 == 0]
# print(ev_nms)
num_list = [1, 2, 3, 4, 5]
num_result = [(n, 'even') if n % 2 == 0 else (n, 'odd') for n in num_list]
# print(num_result)


#filter()
filter_words = ['tree', 'sky', 'mountain', 'river', 'cloud', 'sun']
def filered_func(word):
    return len(word) > 4
f_words = list(filter(filered_func, filter_words)) #It accepts a function, an iterable for its arguments
# print(f_words)


#map()
celcius = [0, 10, 20, 30, 40, 50]
def cel_to_fa(temp):
    return (temp * 9/5) + 32
fahrenheit = list(map(cel_to_fa, celcius))
# print(fahrenheit)


#sum()
num_sum = [41, 19, 20, 5]
normal_sum = sum(num_sum)
# print(normal_sum)
tot_sum = sum(num_sum, 15) # will start with 15, + num_sum 
# print(tot_sum)


#Lambda Functiom
lam_num = [1, 2, 3, 4, 5, 6, 7]
evn_num = list(filter(lambda x: x % 2 == 0, lam_num))
# print(evn_num) 


#Dictionaries
pizza_dictionary = {
    'name' : 'Pizza',
    'price' : 25,
    'calories_per_slice': 250,
    'toppings': ['mozzarella', 'basil']
}
halim_dictionary = dict([('h_name','Rezauler Halim'), ('h_price',100), ('h_available', 'everyday')])
# print(pizza_dictionary['name'])
# pizza_dictionary['name'] = 'Margharita Pizza'
# print(pizza_dictionary.values())
# print(pizza_dictionary.keys())
# print(pizza_dictionary.items())
# halim_dictionary.pop('h_available')
# halim_dictionary.update({'h_price':80, 'location':'Mohammadpur'})
# halim_dictionary.clear()
# print(halim_dictionary.popitem())
# print(halim_dictionary)


#Dictionary Loop
loop_dictionary = {
    'Laptop' : 920,
    'Smartphone' : 665,
    'Tablet' : 279,
    'Headphones' : 81
}
# for pro, price in loop_dictionary.items(): #or only loop_dictionary/.key()/.values()
#     print(pro, price)
for prod, pris in loop_dictionary.items():
    loop_dictionary[prod] = round(pris * 0.8)
# print(loop_dictionary)

# for index, product in enumerate(loop_dictionary.items(), 1): #1 is initial count
#     print(index, product)
# print('Laptop' in loop_dictionary)


#Set
first_set = {1, 2, 3, 4, 5}
# print(type(first_set))
set_func = set({'first', 'second', 3})
first_set.add(6) #add takes 1 argument
first_set.remove(3)
first_set.discard(5)
# first_set.clear()
# print(first_set)

my_set = {1, 2, 3, 4, 5}
your_set = {2, 3, 4, 6}
# print(your_set.issubset(my_set)) #is all element of your_set are in my_set
# print(my_set.issuperset(your_set)) #is my_set have all elements of your_set
# print(my_set.isdisjoint(your_set)) #is they don't have common elements

union_set = my_set | your_set #addition
intersection_set = my_set & your_set #common
difference_set = my_set - your_set #subtraction
symmetric_set = my_set ^ your_set #without common
# print(union_set)
# print(intersection_set)
# print(difference_set)
# print(symmetric_set)

my_set -= your_set #also use |=, &=, ^= assignment operator
# print(my_set)
# print(2 in my_set)


#Modules Import -- Math
import math #or re, random, datetime and others module.  Should write in first line
math.sqrt(81)
# import math as m
# m.sqrt(81)
# print(math.pi)

# from math import radians, sin, cos
# angle_degrees = 40
# angle_radians = radians(angle_degrees)
# sine_value = sin(angle_radians)
# cos_value = cos(angle_radians)
# print(sine_value)
# print(cos_value)

# from math import *
# print(sqrt(36))
# print(exp(5))


#DateTime
import datetime
b_day = datetime.date(1997, 8, 21)
# print(b_day.day)
# print(b_day.month)
# print(b_day.year)


#Regular Expression
import re
sentence_re = 'I love my family.'
result_re = re.search('love', sentence_re)
# print(result_re)
# print(result_re.group())
# print(result_re.span())
# print(re.search('hate', sentence_re))
# print(re.search('Love', sentence_re))
# print(re.search('Love', sentence_re, re.IGNORECASE))

room_re = 'Room 42B'
# print(re.search(r'\d', room_re))
# print(re.search(r'\d+', room_re))
# print(re.search(r'go*al', 'What a gooooal!'))
# print(re.search(r'colou?r', 'My favorite color is green'))
# print(re.search(r'\d{4}', 'Hotel 42, built in 1987'))
# print(re.search(r'\d{2,6}', 'Our cash was 13000 taka in 1997'))
cart_re = 'You have 5 ITEMs in your cart'
# print(re.search(r'\d+ items', cart_re, re.IGNORECASE))

# print(re.match(r'\d+', '42 apples'))
# print(re.match(r'\d+', 'Apples: 42'))

time_re = '10:30pm'
# print(re.search(r'\d+:\d+', time_re))
# print(re.fullmatch(r'\d+:\d+', time_re))
# print(re.fullmatch(r'\d+:\d+', '12:00pm'))
# print(re.fullmatch(r'\d+:\d+', '12:00'))

menu_re = 'Coffee costs 3 dollars, tea costs 2, and cake costs 5.'
# print(re.findall(r'\d+', menu_re))
# print(re.findall(r'\d+', 'No numbers'))

message_re = 'My phone number is 555 0123'
# print(re.sub(r'\d', '*', message_re))
# print(re.sub(r'\d', '*', message_re, count=5))
# print(re.sub('cats', 'mouses', 'Cats and cats', flags=re.IGNORECASE))


#pdb Module
# import pdb
def divide_pdb(a, b):
    # pdb.set_trace()
    return a / b
# print(divide_pdb(52, 6))


#IDE tools
def divide_vs_code(a, b):
    result_vs_code = a / b
    return result_vs_code
# print(divide_vs_code(25, 4))
# print(divide_vs_code(71, 8))


#Exception Handling
# try:
#     x = 10 / 2
# except ZeroDivisionError:
#     print('You can not divide by zero!')
# else:
#     print('Division successful!:', x)
# finally:
#     print('This block always execute!')

# try:
#     a_exception = int('abc')
#     b_exception = 10 / a_exception
# except ValueError as ve:
#     print('That was not a valid number!!')
#     print(f'Error occured! {ve}')
# except ZeroDivisionError:
#     print("Can't divide by zero!")

# try:
#     ex_num = 0
#     ex_re = 10 / ex_num
# except (ValueError, ZeroDivisionError) as e:
#     print('Exception: ', e)


#raise exception
def ck_age(age):
    if age < 0:
        raise ValueError('Age cannot be negative')
    return age

try:
    ck_age(-8)
except ValueError as e:
    pass
    # print(f'Error: {e}')

def process_data(data):
    try:
        result = int(data)
        return result * 2
    except ValueError:
        # print('Invalid data received!')
        raise

try:
    process_data('abc')
except ValueError:
    pass
    # print('Handled at higher level')

class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f'Insufficient funds: ${balance} available, ${amount} requested')

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount

try:
    new_balance = withdraw(150, 180)
except InsufficientFundsError as e:
    pass
    # print(f'Transaction failed: {e}')

# def parse_config(filename):
#     try:
#         with open(filename, 'r') as file:
#             data = file.read()
#             return int(data)
#     except FileNotFoundError:
#         raise ValueError('Configuration file is missing') from None
#     except ValueError as e:
#         raise ValueError('Invalid configurtation format') from e
# config = parse_config('config.txt')

def calculate_square_root(number):
    if number < 0:
        raise ValueError('Cannot calculate square root for negative number')
    return number ** 0.5
try:
    result_sr = calculate_square_root(-5)
except ValueError as e:
    pass
    # print(f'Invalid input: {e}')


#Class & Objects
class Dog:

    species = 'Bulldog' #class attribute

    def __init__(self, name, age):
        self.name = name #instance attribute
        self.age = age

    def bark(self):
        print(f'{self.name.upper()} says ghew ghew!! I\'m {self.age} years old!')

# print(Dog.species)

dog_1 = Dog('Helen', 2)
dog_2 = Dog('Anaita', 4)

# dog_1.bark()
# dog_2.bark()

class Car:
    def __init__(self, color, model):
        self.color = color
        self.model = model

    def describe(self):
        return f'This car is a {self.color} {self.model}'

car1 = Car('red', 'Bugatti Chirron 900')
car2 = Car('yellow', 'Lambourghini 502')

car_1 = Car('black', 'Audi')
car_2 = Car('blue', 'BMw')

# print(car1.color)
# print(car2.color)
# print(car1.model)
# print(car2.model)

# print(car_1.describe())
# print(car_2.describe())


#Special Methods
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __len__(self):
        return self.pages

    def __str__(self):
        return f'"{self.title}" has {self.pages} pages.'

    def __eq__(self, value):
        return self.pages == value.pages

book1 = Book('Harry Potter', 1580)
book2 = Book('The Eight', 1580)

# try:
#     print(len(book1))
# except TypeError:
#     print('TypeError: Object of the book has no len()')
# print(str(book1))
# print(book1 == book2)

# print(book1.__len__())
# print(len(book2))
# print(book2.__str__())
# print(str(book1))
# print(book1 == book2)
# print(book1 is book2)


#Object Attributes
#getattr()
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person = Person('John Doe', 28)

# attr_name = input('Enter an attribute name to see: ')
# print(getattr(person, attr_name, 'Attribute not found!'))

# print(getattr(person, 'name'))
# print(getattr(person, 'age'))
# print(getattr(person, 'city', 'Milano'))

for attr in dir(person):
    if not attr.startswith('__') and not callable(getattr(person, attr)):
        value = getattr(person, attr)


#setattr()
class Configur:
    pass

setting_data = {
    'server_url': 'https://api.example.com',
    'timeout_sec': 30,
    'max_retries': 5
}

config = Configur()

for attr_key, attr_val in setting_data.items():
    setattr(config, attr_key, attr_val)

# print(config.server_url)


#hasattr()
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

prod_a = Product('T-shirt', 24)

required_attributes = ['name', 'price', 'inventory_id']

for attr in required_attributes:
    if not hasattr(prod_a, attr):
        pass
        # print(f'Error: product is missing for required attribute: {attr}')
    else:
        pass
        # print(f'{attr}: {getattr(prod_a, attr)}')


#delattr()
class UserSession:
    def __init__(self, user_id, token):
        self.user_id = user_id
        self.auth_token = token #sensitive
        self.temp_counter = 0 #temporary

session = UserSession(101, '2fc75e1ngs')

attributes_to_clean = ['auth_token', 'temp_counter']

for attr in attributes_to_clean:
    if hasattr(session, attr):
        delattr(session, attr)
#         print(f'Removed attribute: {attr}')
# print('\nFinal attribute remaning:')

for attr in dir(session):
    if not attr.startswith('__') and not callable(getattr(session, attr)):
        pass
        # print(f' - {attr}: {getattr(session, attr)}')

