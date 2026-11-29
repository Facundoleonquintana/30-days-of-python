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
print(pepe.endswith('coding'))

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







#List exercises 

#Declare an empty list
mi_lista= []

#declare a list with more than 5 items
mi_lista= ['item1', 'item2', 'item3', 'item4', 'item5', 'item6']

#find the length of your list
print(len(mi_lista))

#Get the first item, the middle item and the last item of the list
mi_lista= ['item1', 'item2', 'item3', 'item4', 'item5', 'item6']

print('first item:', mi_lista[0])
print('middle item:', mi_lista[len(mi_lista)//2])
print('last item:', mi_lista[-1])

#Declare a list called mixed_data_types, put your(name, age, height, marital status, address)
mixed_data_types= ['Leon', 35, 1.75, 'married', 'Argentina']

#Declare a list variable named it_companies and assign initial values Facebook, Google, Microsoft, Apple, IBM, Oracle and Amazon.
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]

#Print the list using print()
print(it_companies)

#Print the number of companies in the list
print('number of companies in the list:', len(it_companies))

#Print the first, middle and last company
print('first company:', it_companies[0])
print('middle company in the list:', it_companies[len(it_companies)//2])
print('last company in the list:', it_companies[-1])

#Print the list after modifying one of the companies
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
it_companies[2]= 'NVDA'
print(it_companies)

#Add an IT company to it_companies
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
it_companies.append("Tesla")
print(it_companies)

#Insert an IT company in the middle of the companies list
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
it_companies.insert(len(it_companies)//2, "it company")
print(it_companies)

#Change one of the it_companies names to uppercase (IBM excluded!)
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
print(it_companies[3].upper())

#Join the it_companies with a string '#;  '

it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
print('#; '.join(it_companies))

#Check if a certain company exists in the it_companies list.
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
print('Facebook' in it_companies)

#Sort the list using sort() method
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
it_companies.sort()
print(it_companies)

# Reverse the list in descending order using reverse() method
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
it_companies.sort(reverse=True)
print(it_companies)

#Slice out the first 3 companies from the list
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
print(it_companies[0:3])

#Slice out the last 3 companies from the list
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
print(it_companies[-3:])

#Slice out the middle IT company or companies from the list
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM",  "Oracle", "Amazon"]
print(it_companies[len(it_companies)//2])

#Remove the first IT company from the list
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
it_companies.remove("Facebook")
print(it_companies)

#remove the middle IT company or companies from the list
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
it_companies.remove(it_companies[len(it_companies)//2])
print(it_companies)

#remove the last IT company from the list
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"]
it_companies.remove(it_companies[-1])
print(it_companies)

#Remove all IT companies from the list
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM",  "Oracle", "Amazon"]
it_companies.clear()
print(it_companies )

#Destroy the IT companies list
it_companies = ["Facebook", "Google", "Microsoft", "Apple", "IBM",  "Oracle", "Amazon"]
del it_companies

#Join the following lists:

front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
joineddd= front_end + back_end
print(joineddd)

#After joining the lists in question 26. Copy the joined list and assign it to a variable full_stack, then insert Python and SQL after Redux.
front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']
joineddd= front_end + back_end
full_stack= joineddd.copy()
full_stack.insert(5, 'Python')
full_stack.insert(6, 'SQL')
print(full_stack)

#Exercises: Level 2
#The following is a list of 10 students ages:

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
#Sort the list and find the min and max age
ages.sort()
min_age= ages[0]
max_age=ages[-1]
print('minimum age:',min_age)
print('maximum age:', max_age)

#Add the min age and the max age again to the list
ages.append(min_age)
ages.append(max_age)
print(ages)


#Find the median age (one middle item or two middle items divided by two)
ages.sort()
middle_item= len(ages)//2 
second_middle_item= middle_item -1
median_age= (ages[middle_item] + ages[second_middle_item])/2 

print(median_age)

#Find the average age (sum of all items divided by their number )
pepe= sum(ages)
pipa= len(ages)
pepa= pepe / pipa
print('median average age:', pepa)

#Find the range of the ages (max minus min)
ages.sort()
max_min_range= ages[-1] - ages[0]
print(max_min_range)

#Compare the value of (min - average) and (max - average), use abs() method
diff_min = abs(min_age - median_age)
diff_max = abs(max_age - median_age) 

print("Min distance from average:", diff_min)
print("Max distance from average:", diff_max)
print("Is min farther from average than max?", diff_min > diff_max)

#find the middles countries in the list 
countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
];

print('middle country in the list:', countries[len(countries)//2])

#Divide the countries list into two equal lists if it is even if not one more country for the first half.

middle = (len(countries) + 1) // 2
first_half = countries[:middle]
second_half = countries[middle:]

print("First half:", first_half)
print("Second half:", second_half)

#['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']. Unpack the first three countries and the rest as scandic countries.

countries = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']

first_country, second_country, third_country, *scandic_countries = countries

print(first_country)      
print(second_country)     
print(third_country)     
print(scandic_countries)  
