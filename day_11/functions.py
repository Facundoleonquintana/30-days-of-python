#Declare a function add_two_numbers. It takes two parameters and it returns a sum.

def add_two_numbers (a, b):
    return a + b

#Area of a circle is calculated as follows: area = π x r x r. Write a function that calculates area_of_circle.
def area_of_circle (r):
    pi = 3.14
    area = pi * r * r
    return area

#Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments.
#Check if all the list items are number types. If not do give a reasonable feedback.

def add_all_nums(*args):
    if not all(isinstance(x, (int, float)) for x in args):
        return "Error: All arguments must be numbers"
    return sum(args)    

#Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. Write a function which converts °C to °F, convert_celsius_to-fahrenheit.
def convert_celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit
print(convert_celsius_to_fahrenheit(0))

#Write a function called check-season, it takes a month parameter and returns the season: Autumn, Winter, Spring or Summer.
def check_season(month):
    month = month.lower()
    if month in ['december', 'january', 'february']:
        return "Winter"
    elif month in ['march', 'april', 'may']:
        return "Spring"
    elif month in ['june', 'july', 'august']:
        return "Summer"
    elif month in ['september', 'october', 'november']:
        return "Autumn"
    else:
        return "Invalid month"

print(check_season('june'))

#Write a function called calculate_slope which return the slope of a linear equation
def calculate_slope(x1, y1, x2, y2):
    if x2 - x1 == 0:
        return "Slope is undefined (vertical line)"
    slope = (y2 - y1) / (x2 - x1)
    return slope
print(calculate_slope(1, 2, 3, 4))

#Quadratic equation is calculated as follows: ax² + bx + c = 0. Write a function which calculates solution set of a quadratic equation, solve_quadratic_eqn.    


#Declare a function named print_list. It takes a list as a parameter and it prints out each element of the list.
def print_list(lst):
    for item in lst:
        print(item)

#Declare a function named reverse_list. It takes an array as a parameter and it returns the reverse of the array (use loops).
def reverse_list(arr):
    reversed_arr = []
    for i in range(len(arr) - 1, -1, -1):
        reversed_arr.append(arr[i])
    return reversed_arr     
print(reverse_list([1, 2, 3]))
# [5, 4, 3, 2, 1]
print(reverse_list(["A", "B", "C"])) 
# ["C", "B", "A"]

#Declare a function named capitalize_list_items. It takes a list as a parameter and it returns a capitalized list of items
def capitalize_list_items(lst):
    capitalized_lst = []
    for item in lst:
        capitalized_lst.append(item.capitalize())
    return capitalized_lst
print(capitalize_list_items(["hello", "world"])) 

#Declare a function named add_item. It takes a list and an item parameters. It returns a list with the item added at the end.   
def add_item(lst, item):
    lst.append(item)
    return lst  


food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk'];
print(add_item(food_stuff, 'Meat'))     # ['Potato', 'Tomato', 'Mango', 'Milk','Meat'];
numbers = [2, 3, 7, 9];
print(add_item(numbers, 5))      # [2, 3, 7, 9, 5]

#Declare a function named remove_item. It takes a list and an item parameters. It returns a list with the item removed from it.
def romve_item(lst, item):
    if item in lst:
        lst.remove(item)
    return lst

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk','Meat'];
print(romve_item(food_stuff, 'Mango'))     # ['Potato', 'Tomato', 'Milk','Meat'];
numbers = [2, 3, 7, 9, 5];             
print(romve_item(numbers, 3))      # [2, 7, 9, 5]

#Declare a function named sum_of_numbers. It takes a number parameter and it adds all the numbers in that range.
def sum_of_numbers(n):
    total = 0
    for i in range(n + 1):
        total += i
    return total    
print(sum_of_numbers(5))

#Declare a function named sum_of_odds. It takes a number parameter and it adds all the odd numbers in that range.
def sum_of_odds(p):
    total = 0
    for i in range(p + 1):
        if i % 2 != 0:
            total += i
    return total    


#Declare a function named sum_of_evens. It takes a number parameter and it adds all the even numbers in that - range.
def sum_of_evens(p):
    total = 0
    for i in range (p+1):
        if i % 2 == 0:
            total = total + i
    return total
print(sum_of_evens(5))


#Declare a function named evens_and_odds . It takes a positive integer as parameter and it counts number of evens and odds in the number.
def evens_and_odds(num):
    if num < 0 :
        return "error: Please enter a positive number"
    evens = 0   
    odds = 0
    for i in range (num + 1):
        if i % 2 == 0:
            evens = evens + 1
        elif i % 2 != 0:
            odds = odds + 1
    return evens, odds
print(evens_and_odds(100)) 

#Call your function factorial, it takes a whole number as a parameter and it return a factorial of the number
def factorial(n):
    if n < 0:
        return "Error: Factorial is not defined for negative numbers"
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
print(factorial(5))

#Call your function is_empty, it takes a parameter and it checks if it is empty or not
def is_empty(param):
    if param:
        return False
    else:
        return True
print(is_empty([]))  
print(is_empty([1, 2, 3]))      

#Write different functions which take lists. They should calculate_mean, calculate_median, calculate_mode, calculate_range, calculate_variance, calculate_std (standard deviation).
def calculate_mean(lst):
    if not lst:
        return "Error: List is empty"
    return sum(lst) / len(lst)

def calculate_median(lst):
    if not lst:
        return "Error: List is empty"
    sorted_lst = sorted(lst)
    n = len(sorted_lst)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_lst[mid - 1] + sorted_lst[mid]) / 2
    else:
        return sorted_lst[mid]      

def calculate_mode(lst):
    if not lst:
        return "Error: List is empty"
    frequency = {}
    for item in lst:
        frequency[item] = frequency.get(item, 0) + 1
    max_freq = max(frequency.values())
    modes = [key for key, value in frequency.items() if value == max_freq]
    if len(modes) == len(frequency):
        return "No mode"
    return modes        
def calculate_range(lst):
    if not lst:
        return "Error: List is empty"
    return max(lst) - min(lst)
      
def calculate_variance(lst):
    if not lst:
        return "Error: List is empty"
    mean = calculate_mean(lst)
    variance = sum((x - mean) ** 2 for x in lst) / len(lst)
    return variance    
    
def calculate_std(lst):
    if not lst:
        return "Error: List is empty"
    variance = calculate_variance(lst)
    std_dev = variance ** 0.5
    return std_dev  

#Write a function called greet which takes a default argument, name. If no argument is supplied it should print "Hello, Guest!", otherwise it should greet the person by name.
def greet(name="Guest"):
    return f"Hello, {name}!"

print(greet())  # Output: Hello, Guest!
print(greet("Alice"))    # Output: Hello, Alice!

#Create a function called show_args to take an arbitrary number of named arguments and print their names and values.
def show_args(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

show_args(name="Alice", age=30, city="New York")
# Received: name: Alice, age: 30, city: New York
show_args(name="Bob", pet="Fluffy, the bunny")
# Received: name: Bob, pet: Fluffy, the bunny

#Write a function called is_prime, which checks if a number is prime.
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True 
print(is_prime(4))
print(is_prime(7))  

#Write a functions which checks if all items are unique in the list.
def are_items_unique(lst):
    return len(lst) == len(set(lst))
print(are_items_unique([1, 2, 3, 4, 5, 2])) 

#Write a function which checks if all the items of the list are of the same data type.
def are_same_data_type(list):
    if not list:
        return True  
    first_type = type(list[0])
    for item in list:
        if type(item) != first_type:
            return False
    return True 
print(are_same_data_type([1, 2, 3, 4]))
print(are_same_data_type(['a', 'b', 'c']))

#Write a function which check if provided variable is a valid python variable
def is_valid_variable(var):
    import keyword
    if not var.isidentifier() or keyword.iskeyword(var):
        return False
    return True
print(is_valid_variable("my_var"))



#Go to the data folder and access the countries-data.py file.
#Create a function called the most_spoken_languages in the world. It should return 10 or 20 most spoken languages in the world in descending order
#Create a function called the most_populated_countries. It should return 10 or 20 most populated countries in descending order.
