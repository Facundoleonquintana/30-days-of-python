#Create an empty dictionary called dog
dog = {}

#Add name, color, breed, legs, age to the dog dictionary

dog = {
    'name':'mollo',
       'color':'negro',
       'breed':'callejero',
       'legs':'chico',
       'age':'6'
       }

#Create a student dictionary and add first_name, last_name, gender, age, marital status, skills, country, city and address as keys for the dictionary

student_dct = {'firs_name':'che',
               'last_name':'guevara',
               'gender':'male',
               'age':'245',
               'marital status':'single',
               'skills':['python','sql','excel','power_bi'],
               'country':'Argentina',
               'city':'la perla',
               'address':'avenida juniors boca'
               }



#Get the length of the student dictionary

print(len(student_dct))

#Get the value of skills and check the data type, it should be a list

print(student_dct['skills'])
print(type (student_dct['skills']))

#Modify the skills values by adding one or two skills
student_dct['gender']= ['girl','male']
student_dct['skills'].append('tableu')
student_dct['skills'].append('pepe')
print(student_dct['skills'])
print(student_dct['gender'])

#Get the dictionary keys as a list

keys= student_dct.keys()
print(keys)


#Get the dictionary values as a list

values= student_dct.values()
print(values)

#Change the dictionary to a list of tuples using items() method

print(student_dct.items())


#Delete one of the items in the dictionary

del student_dct['marital status']

print(student_dct)

#Delete one of the dictionaries

del dog

