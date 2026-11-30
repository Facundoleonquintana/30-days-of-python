#Exercises: Level 1
#Create an empty tuple
#Create a tuple containing names of your sisters and your brothers (imaginary siblings are fine)
#Join brothers and sisters tuples and assign it to siblings
#How many siblings do you have?
#Modify the siblings tuple and add the name of your father and mother and assign it to family_members


empty_tuple= ()
empty_tuple= tuple()
print(empty_tuple)

brothers= ('Enzo', 'Hugo', 'Luciano')
sisters= ('Agus', 'Lourdes')

siblings= brothers + sisters

print(len(siblings)) #5

father_mother= ('Ale', 'Vivi')
family_members= siblings + father_mother
print(family_members)

#Exercises: Level 2
#Unpack siblings and parents from family_members
#Create fruits, vegetables and animal products tuples. Join the three tuples and assign it to a variable called food_stuff_tp.
#Change the about food_stuff_tp tuple to a food_stuff_lt list
#Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list.
#Slice out the first three items and the last three items from food_stuff_lt list
#Delete the food_stuff_tp tuple completely
#Check if an item exists in tuple:
#Check if 'Estonia' is a nordic country

#Check if 'Iceland' is a nordic country

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')

unpack_family = family_members[:]
print(unpack_family)

fruits= ('banana','pera','manzana', 'naranjas')
vegetables= ('carrot', 'potatoes', 'tomatoes')
animal_products= ('butter', 'milk','cheese')
food_stuff_tp= fruits + vegetables + animal_products
print(food_stuff_tp)

food_stuff_lt= list(food_stuff_tp)

middles= len(food_stuff_lt)//2
middle_items= (food_stuff_lt[middles- 1 ],food_stuff_lt[middles])
print(middle_items)

print(food_stuff_lt[0:3])
print(food_stuff_lt[-3:])

del food_stuff_tp


print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)



