import sys
from pathlib import Path

# Permite importar "data" aunque ejecutes este archivo desde day_10
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import data.countries_data as countries_data
#Exercises: Level 1
#Iterate 0 to 10 using for loop, do the same using while loop.
for i in range (11):
    print(i)

i= 0 
while i <= 10:
    print(i)
    i += 1

#Iterate 10 to 0 using for loop, do the same using while loop.
for b in range (10, -1, -1):
    print(b)

b = 10
while b >= 0:
    print(b)
    b -= 1

#Write a loop that makes seven calls to print(), so we get on the output the following triangle:
for i in range(1, 8):
    print("#" * i)
    
#Use nested loops to create the following:
for fila in range(1, 9):                  
    i = ""
    for col in range(1, 9):       
        i += "# "
    print(i)             

#Print the following pattern:


for i in range(11):
    print(i, "x", i, "=", i * i)

#Iterate through the list, ['Python', 'Numpy','Pandas','Django', 'Flask'] using a for loop and print out the items.
list=['Python', 'Numpy','Pandas','Django', 'Flask']

for skills in list:
    print(skills)
    if skills == 'Django':
          break

#Use for loop to iterate from 0 to 100 and print only even numbers
for i in range(0, 101):
    if i % 2 == 0:
        print(i)

#Use for loop to iterate from 0 to 100 and print only odd numbers
for i in range (1,101,2):
    print(i)

#Use for loop to iterate from 0 to 100 and print the sum of all numbers.
"""The sum of all numbers is 5050."""
total= 0 
for i in range(101):
    total = total + i
    print(total)

#Use for loop to iterate from 0 to 100 and print the sum of all evens and the sum of all odds.
suma_pares = 0
suma_impares = 0

for i in range(101):
    if i % 2 == 0:
        suma_pares = suma_pares + i
    else:
        suma_impares = suma_impares + i

print("Suma de pares:", suma_pares)      # 2550
print("Suma de impares:", suma_impares)  # 2500


# Loop through the countries and extract all the countries containing the word land.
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

for word_land in countries:
    if "land" in word_land:
        print(word_land)

#This is a fruit list, ['banana', 'orange', 'mango', 'lemon'] reverse the order using loop.
lista_frutas = ['banana', 'orange', 'mango', 'lemon']
invertida= []
for i in range (3,-1,-1):
        invertida.append(lista_frutas[i])

print(invertida)

#Go to the data folder and use the countries_data.py file.
#What are the total number of languages in the data
#Find the ten most spoken languages from the data
#Find the 10 most populated countries in the world



paises = countries_data.countries_data
idiomas_vistos = []

for pais in paises:
    for idioma in pais["languages"]:
        if idioma not in idiomas_vistos:
            idiomas_vistos.append(idioma)

print("Total de idiomas:", len(idiomas_vistos))


#Find the ten most spoken languages from the data

# countries_data ya está importado al inicio del archivo

paises = countries_data.countries_data
conteo_idiomas = {}

for pais in paises:
    for idioma in pais["languages"]:
        if idioma in conteo_idiomas:
            conteo_idiomas[idioma] += 1
        else:
            conteo_idiomas[idioma] = 1

ordenados = sorted(conteo_idiomas.items(), key=lambda item: item[1], reverse=True)

for idioma, cantidad in ordenados[:10]:
    print(f"{idioma}: {cantidad}")


#Find the 10 most populated countries in the world

# countries_data ya está importado al inicio del archivo

paises = countries_data.countries_data

paises_ordenados = sorted(
    paises,
    key=lambda pais: pais["population"],
    reverse=True
)

for pais in paises_ordenados[:10]:
    print(f"{pais['name']}: {pais['population']}")