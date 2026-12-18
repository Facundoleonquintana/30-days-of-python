
countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


#Explain the difference between map, filter, and reduce.
"""All three apply a function to an iterable,
 but map transforms every item, filter keeps only the items that match a condition,
   and reduce combines all items into a single final result."""

#Explain the difference between higher order function, closure and decorator
"""A higher-order function accepts or returns a function,
 a closure is a returned inner function that remembers variables from its outer scope,
   and a decorator is a higher-order function (usually a closure)
 that wraps another function to add behavior."""

#Define a call function before map, filter or reduce, see examples.

def format_country_code(country):
    return country[:3].upper()
country_codes = list(map(format_country_code, countries))
print(country_codes)

def has_long_names(name):
    return len(name) >= 7
long_names = list(filter(has_long_names,names))
print(long_names)

from functools import reduce

def total_sum(total, num):
    return total + num
total2 = reduce(total_sum, numbers)
print(total2)

#Use for loop to print each country in the countries list.
for country in countries:
    print(country)

#Use for to print each name in the names list.
for name in names:
    print(name)

#Use for to print each number in the numbers list
for number in numbers:
    print(number)

#Use map to create a new list by changing each country to uppercase in the countries list

def countries_uppercase(paises_mayuscula):
    return paises_mayuscula.upper()
country_uppercase = list(map(countries_uppercase, countries))
print(country_uppercase)

#Use map to create a new list by changing each number to its square in the numbers list

def numero_cuadrado(numero):
    return numero ** 2
numeros_cuadrados_todos = list(map(numero_cuadrado, numbers))
print(numeros_cuadrados_todos)

#Use map to change each name to uppercase in the names list
def names_uppercase(nombres):
    return nombres.upper()
nombres_uppercase = list(map(names_uppercase, names))
print(nombres_uppercase)

#Use filter to filter out countries containing 'land'.
def tiene_land(country):
    return "land" in country
countries_with_land = list(filter(tiene_land, countries))
print(countries_with_land)

#Use filter to filter out countries having exactly six characters.
def seis_caracteres(paises):
    if len(paises) == 6:
        return True
    return False
paises_con_6caracteres = list(filter(seis_caracteres, countries))
print(paises_con_6caracteres)

# Use filter to filter out countries containing six letters and more in the country list.
def six_letters_only(country):
    only_letters = "".join(char for char in country if char.isalpha())
    return len(only_letters) >= 6

six_letters_countries = list(filter(six_letters_only, countries))
print(six_letters_countries)

#Use filter to filter out countries starting with an 'E'
def countries_wiht_E(pais):
    return "e" in pais[:1].lower()
pais_wiht_E = list(filter(countries_wiht_E, countries))
print(pais_wiht_E)

#Chain two or more list iterators (eg. arr.map(callback).filter(callback).reduce(callback))
from functools import reduce

def longitud_nombre(nombre):
    return len(nombre)
tota_letras_largo = reduce(lambda acc, largo: acc + largo, filter(lambda largo: largo > 6, map(longitud_nombre, names)), 0,) 
print(tota_letras_largo)

def a_mayuscula(pais):
    return pais.upper()
seleccionados = reduce(lambda acc, pais: f"{acc}/{pais}" if acc else pais,
    filter(
        lambda pais: pais.startswith(('E','F')), map(a_mayuscula, countries)
        ),'',
    )
print(seleccionados)

#Declare a function called get_string_lists which takes a list as a parameter and then returns a list containing only string items.
def get_string_lists(lista):
    return list(filter(lambda pepe: isinstance(pepe, str),lista))


#Use reduce to sum all the numbers in the numbers list.
from functools import reduce
def sum_numbers(all):
    return reduce(lambda sum, x: sum + x, all ,0)
print(sum_numbers(numbers))

#Use reduce to concatenate all the countries and to produce this sentence: Estonia, Finland, Sweden, Denmark, Norway, and Iceland are north European countries
from functools import reduce

def concatenate_all(countries_norte):
    return reduce(
        lambda acc, item: (
            f"{acc}{item[1]}, and "
            if item[0] == len(countries_norte) - 2
            else f"{acc}{item[1]}, "
        ),
        enumerate(countries_norte),
        "",
    )
print(concatenate_all(countries)) 

#Declare a function called categorize_countries that returns a list of countries with some common pattern (you can find the countries list in this repository as countries.js(eg 'land', 'ia', 'island', 'stan')).
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from data.countries_list import countries

def categorize_countries(common):
    return [
        country for country in countries if common.lower() in country.lower()
    ]
print(categorize_countries("land"))


#Create a function returning a dictionary, where keys stand for starting letters of countries and values are the number of country names starting with that letter.
def letters_names(pepe):
    resultado = {}
    for pais in pepe:
        letra = pais[0].upper()
        if letra in resultado:
            resultado[letra] += 1
        else:
            resultado[letra] = 1
    return resultado
print(letters_names(countries))

#Declare a get_first_ten_countries function - it returns a list of first ten countries from the countries.js list in the data folder.
def get_first_ten_countries(pepe):
    return pepe[:10]
print(get_first_ten_countries(countries))

#Declare a get_last_ten_countries function that returns the last ten countries in the countries list.
def get_last_ten_countries(pepe):
    return pepe[-10:]
print(get_last_ten_countries(countries))
#from countries_data.py

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from data.countries_data import countries_data

#Sort countries by name, by capital, by population
def ordenar_por_nombre(countries):
    return sorted(countries, key=lambda c: c["name"])

def ordenar_por_capital(countries):
    return sorted(countries, key=lambda c: c["capital"])

def ordenar_por_poblacion(countries):
    return sorted(countries, key=lambda c: c["population"], reverse=True)

for pais in ordenar_por_poblacion(countries_data)[:3]:
    print(pais["name"], pais["population"])

    
#Sort out the ten most spoken languages by location.

from collections import Counter
def most_spoken_languages(countries, top=10):
    counts = Counter()
    for country in countries:
        languages = country.get("languages", [])
        if isinstance(languages, list):
            counts.update(languages)

    return counts.most_common(top)
print(most_spoken_languages(countries_data))

#Sort out the ten most populated countries.
def most_populated_countries(countries, top=10):
    ordered = sorted(
        countries, key= lambda country: country.get("population", 0), reverse=True,
    )
    top_countries = ordered[:top]
    return[
        {"country": c.get("name"), "population": c.get("population", 0)}
        for c in top_countries
    ]
print(most_populated_countries(countries_data))

