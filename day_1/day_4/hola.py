#excercise day 4 step by step
#Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.
str1 = 'Thirty'
str2 = 'Days'
str3 = 'Of'
str4 = 'Python'
result = str1 + ' ' + str2 + ' ' + str3 + ' ' + str4
print(result)

#Concatenate the string 'Coding', 'For' , 'All' to a single string, 'Coding For All'.
string1= 'Coding'
string2= 'For'
string3= 'All'
result= f'{string1} {string2} {string3}'
print(result)

#Declare a variable named company and assign it to an initial value "Coding For All".
company = "Coding For All"
print(company)

#Change all the characters to uppercase letters using upper() method.
company= "Coding For All"
print(company.upper())

#Change all the characters to lowercase letters using lower() method.
company= "Coding For All"
print(company.lower())

#Use capitalize(), title(), swapcase() methods to format the value of the string Coding For All.
company= "Coding For All"

print(company.capitalize())
print(company.title())
print(company.swapcase())


#Cut(slice) out the first word of Coding For All string.
company= "Coding For All"
first_word= company[0:6]
print(first_word)

#Check if Coding For All string contains a word Coding using the method index, find or other methods.

company= "Coding For All"
sub_string= "Coding"
print( company.index(sub_string) !=1 )



#Replace the word coding in the string 'Coding For All' to Python.
company= "Coding For All"
print(company.replace ('Coding', 'Pythonn'))

#Change "Python for Everyone" to "Python for All" using the replace method or other methods.
pepe="Python for Everyone"
print(pepe.replace('Python for Everyone', 'Python for All'))

#Split the string 'Coding For All' using space as the separator (split()) .
pepe= "Coding For All"
word= pepe.split(' ')
print(word)

#"Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon" split the string at the comma.

pepe= "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
word= pepe.split(', ')
print(word)

#What is the character at index 0 in the string Coding For All.
pepe= "Coding For All"
print(pepe[0])

#what is the last index of the string Coding For All.
pepe = "Coding For All"
last_index = len(pepe) - 1
print(last_index)  # 13

#What character is at index 10 in "Coding For All" string.
pepe= "Coding For All"
print (pepe[10])

#Create an acronym or an abbreviation for the name 'Python For Everyone'.
pepe= "Python For Everyone"
pepe_acronimo= pepe.split()
acronimo= pepe_acronimo[0][0] + pepe_acronimo [1][0] + pepe_acronimo [2][0]
print(acronimo)

#Create an acronym or an abbreviation for the name 'Coding For All'.
pepe= "Coding For All"
pepe_split= pepe.split()
acronimo_split= pepe_split[0][0] + pepe_split[1][0] + pepe_split[2][0]
print(acronimo_split)

#Use index to determine the position of the first occurrence of C in Coding For All.
pepe="Coding For All"
print(pepe.index('g'))

#Use index to determine the position of the first occurrence of F in Coding For All.
pepe= "Coding For All"
print(pepe.index('F'))

#Use rfind to determine the position of the last occurrence of l in Coding For All People.
pepe="coding for All"
print(pepe.rindex('l'))

#Use index or find to find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
pepe= 'You cannot end a sentence with because because because is a conjunction'
print(pepe.index('because'))

#Use rindex to find the position of the last occurrence of the word because in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
pepe= 'You cannot end a sentence with because because because is a conjunction'
print(pepe.rindex('because'))

#Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
pepe= 'You cannot end a sentence with because because because is a conjunction'
pepe_sp= pepe.split()
pepe_because3= pepe_sp[:6] + pepe_sp[9:]
print(' '.join(pepe_because3))

#Find the position of the first occurrence of the word 'because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
pepe= 'You cannot end a sentence with because because because is a conjunction'
print(pepe.find('because'))

#Slice out the phrase 'because because because' in the following sentence: 'You cannot end a sentence with because because because is a conjunction'
pepe= 'You cannot end a sentence with because because because is a conjunction'
pepe_sp= pepe.split()
pepe_because3= pepe_sp[:6] + pepe_sp[9:]
print(' '.join(pepe_because3))

#Does 'Coding For All' start with a substring Coding?
pepe= 'Coding For All'
print(pepe.startswith('Coding'))

#Does 'Coding For All' end with a substring coding?
pepe='Coding For All'
print(pepe.endswith('Coding'))

#'   Coding For All      '  , remove the left and right trailing spaces in the given string.
pepe='   Coding For All      '
print(pepe.strip(' '))

#Which one of the following variables return True when we use the method isidentifier():
pepe= '30DaysOfPython'
thirty_days_of_python= 'thirty_days_of_python'

print(pepe.isidentifier())
print(thirty_days_of_python.isidentifier())

#The following list contains the names of some of python libraries: ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']. Join the list with a hash with space string.
pepe= ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
print(' \ '.join(pepe))

#Use the new line escape sequence to separate the following sentences.~
print('I am enjoying this challenge.\nI just wonder what is next.')

#Use a tab escape sequence to write the following lines
print('Name\t\tAge\tCountry\tCity')
print('Asabeneh\t250\tFinland\tHelsinki')


#Use the string formatting method to display the following:


radius = 10
area = 3.14 * radius ** 2
formatela= 'The area of a circle with radius {} is {:.2f} meters square'.format(radius, area)
print(formatela)     

#Make the following using string formatting methods:
a= 8
b= 6
print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a, b, a - b))
print('{} * {} = {}'.format(a, b, a * b))
print('{} / {} = {:.2f}'.format(a, b, a / b))
print('{} % {} = {}'.format(a, b, a % b))
print('{} // {} = {}'.format(a, b, a // b))
print('{} ** {} = {}'.format(a, b, a ** b))



