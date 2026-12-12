#changing a string to a list of characters 
#first method
language = "Python, Java"
lst = list(language)
print(type(lst))
print(lst)

#second way: list comprehension
lst = [i for i in language]
print(type(lst))
print(lst)

number = [i for i in range (15)]
print(number)

squares= [i * i for i in range (11)]
print(squares)

#it is also to make a list of tuples
number = [(i, i * i) for i in range(11)]
print (number)
#numeros pares
even_numbers = [i for i in range (20) if i % 2 == 0 ]
print(even_numbers)
#numeros impares
odd_numbers = [i for i in range (35) if i % 2 != 0 ]
print(odd_numbers)
#filter postive and even numbers from the list
numbers = [-8, -7, -3, -1, 0, 1, 3, 4, 5, 7, 6, 8, 10]
positive_numbers= [i for i in numbers if i % 2 == 0 and i > 0 ]
print(positive_numbers)

list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list=[number for row in list_of_lists for number in row]
print(flattened_list)

#lambda function
#lambda function is a small anonymous function
print((lambda a, b: a + b)(2,3))

square = lambda x: x * x
print(square(7))

print((lambda x: x * x)(7))

print((lambda a, b, c: a + b * 2 - c + 1)(2, 2, 2))

def power(x):
    return lambda n : x ** n

cube = power(2)(3)
print(cube)


#Filter only negative and zero in the list using list comprehension
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
negative_and_zero = [i for i in numbers if i <= 0]
print(negative_and_zero)

#Flatten the following list of lists of lists to a one dimensional list :
list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]

flattened_list = [number for row in list_of_lists for number in row]
print(flattened_list)

#Using list comprehension create the following list of tuples:

number = [(i, i**i) for i in range(0, 11)]
print(number)

#second try 

result = []

for i in range(11):
    row = (i, i**0, i**1, i**2, i**3, i**4, i**5)
    result.append(row)

for row in result:
    print(row)

result = [
    (i, *(i ** j for j in range(6)))
    for i in range(11)
]

for row in result:
    print(row)

 #checking simples ways of doing with list comprehension   
pepe = [(i, *(i ** t for t in range (6))) for i in range (11)]
for row in pepe:
    print(row)

#Flatten the following list to a new list:
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]

result = []
for row in countries:          # Entra a la sublista: [('Finland', 'Helsinki')]
    for country, city in row:  # Desempaqueta la tupla: country = 'Finland', city = 'Helsinki'
        item = [
            country.upper(),
            country[:3].upper(),
            city.upper()
        ]
        result.append(item)

print(result)
# [['FINLAND', 'FIN', 'HELSINKI'], ['SWEDEN', 'SWE', 'STOCKHOLM'], ['NORWAY', 'NOR', 'OSLO']]

#Change the following list to a list of dictionaries:
countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]

results = []
for row in countries:
    for country, city in row:
        item = {
            'country': country.upper(),
            'city': city.upper()
        }
        results.append(item)

print(results)


#output:
#[{'country': 'FINLAND', 'city': 'HELSINKI'},
#{'country': 'SWEDEN', 'city': 'STOCKHOLM'},
#{'country': 'NORWAY', 'city': 'OSLO'}]


#Change the following list of lists to a list of concatenated strings:
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]

concatenated_names = []
for row in names:
    for first_name, last_name in row:
        full_name = f"{first_name} {last_name}"
        concatenated_names.append(full_name)

print(concatenated_names)


#output
#['Asabeneh Yetaeyeh', 'David Smith', 'Donald Trump', 'Bill Gates']

##Write a lambda function which can solve a slope or y-intercept of linear functions.
slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1) if x2 != x1 else None
print(slope(1, 2, 3, 4))  # Output: 1.0

