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
    for i in range(p+1):
        if i % 2 != 0:
            total = total + i
    return total
print(sum_of_odds(5))

#Declare a function named sum_of_evens. It takes a number parameter and it adds all the even numbers in that - range.
def sum_of_evens(p):
    total = 0
    for i in range (p+1):
        if i % 2 == 0:
            total = total + i
    return total
print(sum_of_evens(5))
