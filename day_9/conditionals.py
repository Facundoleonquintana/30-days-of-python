#Get user input using input(“Enter your age: ”). If user is 18 or older, give feedback: You are old enough to drive. If below 18 give feedback to wait for the missing amount of years. Output:
"""Enter your age: 30
You are old enough to learn to drive.
Output:
Enter your age: 15
You need 3 more years to learn to drive."""

Enter_your_age = int(input("Enter your age: "))
if Enter_your_age >= 18:
    print("You are old enough to learn to drive.")
    
else: 
    years_left = 18 - Enter_your_age
    print(f"You need {years_left} more years to learn to drive.")


#Compare the values of my_age and your_age using if … else. Who is older (me or you)? Use input(“Enter your age: ”) to get the age as input. You can use a nested condition to print 'year' for 1 year difference in age, 'years' for bigger differences, and a custom text if my_age = your_age. Output:
my_age = 25
your_age = int(input("Enter your age: "))


if your_age > my_age :
    diff= your_age - my_age
    if diff == 1: 
     print ("you are 1 year older than me.")
    else:
     print(f"you are {diff} years older than me")
elif your_age < my_age:
   diff= my_age - your_age
   if diff== 1 :
      print("you are 1 year younger than me")
   else:
      print(f"you are {diff} younger than me")
else: 
   print("we have the same age")

  
#Get two numbers from the user using input prompt. If a is greater than b return a is greater than b, if a is less b return a is smaller than b, else a is equal to b. Output:
a= int(input("Enter number one:"))
b= int(input("Enter number two:"))

if a > b : 
   print(f"{a} is greater than {b}")
elif a < b :
      print (f"{a} is smaller than {b}")
else:
   print(f"{a} is equal to {b}")

#Write a code which gives grade to students according to theirs scores:
"""sh
90-100, A
80-89, B
70-79, C
60-69, D
0-59, F
"""
results_score= int(input("Enter your score:"))
if results_score >= 90 and results_score <= 100:
   print("you have an A ")
elif results_score >= 80 and results_score <= 89:
       print("you have an B ")
elif results_score >= 70 and results_score <= 79:
        print("you have an C ")
elif results_score >= 60 and results_score <= 69:
         print("you have an D ")
else:
   print("you have an F")


#Get the month from user input then check if the season is Autumn, Winter, Spring or Summer. If the user input is: September, October or November, the season is Autumn. December, January or February, the season is Winter. March, April or May, the season is Spring June, July or August, the season is Summer

get_month = input("Introduce the month of the year here: ").strip().lower()

autumn = {"september", "october", "november"}
winter = {"december", "january", "february"}
spring = {"march", "april", "may"}
summer = {"june", "july", "august"}

if get_month in autumn:
  print("We are in Autumn")
elif get_month in winter:
  print("We are in Winter")
elif get_month in spring:
  print("We are in Spring")
elif get_month in summer:
  print("We are in Summer")
else:
  print("Invalid month")

'''sh
fruits = ['banana', 'orange', 'mango', 'lemon']'''


#If a fruit doesn't exist in the list add the fruit to the list and print the modified list. If the fruit exists print('That fruit already exist in the list')

write_a_fruit = input("Write any fruit: ").strip().lower()
fruits = ["banana", "orange", "mango", "lemon"]

if write_a_fruit in fruits:
  print("That fruit already exist in the list")
else:
  fruits.append(write_a_fruit)
  print(fruits)

#* Check if the person dictionary has skills key, if so print out the middle skill in the skills list.
#* Check if the person dictionary has skills key, if so check if the person has 'Python' skill and print out the result.
#* If a person skills has only JavaScript and React, print('He is a front end developer'), if the person skills has Node, Python, MongoDB, print('He is a backend developer'), if the person skills has React, Node and MongoDB, Print('He is a fullstack developer'), else print('unknown title') - for more accurate results more conditions can be nested!
#* If the person is married and if he lives in Finland, print the information in the following format:
person={
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
    }

if 'skills' in person:
  skills = person["skills"]
  middle_index = len(skills) // 2
  print(skills[middle_index])


if "skills" in person and "Python" in person["skills"]:
  print("Python")


person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}

skills = person['skills']

roles = []

if 'JavaScript' in skills and 'React' in skills:
    if len(skills) == 2:
        roles.append('Front end developer')
    else:
        roles.append('Front end skills')

if 'Node' in skills and 'Python' in skills and 'MongoDB' in skills:
    roles.append('Backend developer')

if 'React' in skills and 'Node' in skills and 'MongoDB' in skills:
    roles.append('Fullstack developer')

if roles:
    print('The person is:', ', '.join(roles))
else:
    print('Unknown title')


if person['is_married'] and person['country'] == 'Finland':
    print(f"{person['first_name']} {person['last_name']} lives in Finland. He is married.")