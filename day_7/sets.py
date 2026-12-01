#Exercises: Level 1
#Find the length of the set it_companies
#Add 'Twitter' to it_companies
#Insert multiple IT companies at once to the set it_companies
#Remove one of the companies from the set it_companies
#What is the difference between remove and discard

# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}

length_of_it_companies = len(it_companies)
print(length_of_it_companies)

it_companies.add('Twitter')
print(it_companies)

more_companies= {'nvda','slack','paypal'}
it_companies.update(more_companies)
print(it_companies)

it_companies.remove('Facebook')
print(it_companies)

"""Difference between remove and discard is 
that remove is removing the item and if not in 
the set raise error, contrary discard doesnt raise error.
"""

#Exercises: Level 2
#Join A and B
#Find A intersection B
#Is A subset of B
#Are A and B disjoint sets
#Join A with B and B with A
#What is the symmetric difference between A and B
#Delete the sets completely


# sets
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}


print(A.union(B))

C= A.intersection(B)
print(C)

C1 = A.issubset(B) #A is subset of B cause is inside it
print(C1)

C3= A.isdisjoint(B)  #they do share a common items , thats why false.
print(C3)

A.update(B)
print(A)
B.update(A)
print(B)


A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
C5= A.symmetric_difference(B)
print(C5)

del A
del B

#Exercises: Level 3
#Convert the ages to a set and compare the length of the list and the set, which one is bigger?
#Explain the difference between the following data types: string, list, tuple and set
"""I am a teacher and I love to inspire and teach people.
How many unique words have been used in the sentence?
 Use the split methods and set to get the unique words."""


age = [22, 19, 24, 25, 26, 24, 25, 24]
age_set= set(age)

length_age = len(age)
length_age_set = len(age_set)
print('Length of list', length_age)
print('Length of set', length_age_set)
# The length of a list is bigger 8>5. 

#Difference between string, list, tuple and set: 
# String son una secuencia ordenada e inmutable de caracteres de texto 'abc'
#list [1,2,3] es una coleccion ordenada y modificable que permite elementos duplicados.
#tuple (1,2,3) similar a list pero no se puede modificar una vez creada.
#set {1,2} es una coleccion ordenada e mutable que elimina duplicados automaticamente que permite realizar busquedas rapidas y operaciones matematicas de conjuntos.

{"I am a teacher and I love to inspire and teach people"}
#How many unique words have been used in the sentence?
#Use the split methods and set to get the unique words

words= "I am a teacher and I love to inspire and teach people"
split_words = words.split()
split_words = set(split_words)

print('Unique words : ', split_words)
print('Quantity of unique words:', len(split_words))
