from email.mime import base


age=35
height= 174.0
perro= (1+1j)
print(type(age))
print(type(height)) 
print(type(perro))



b = float(input("Enter base: "))
h = float(input("Enter height: "))

area = 0.5 * b * h

print(area)




a= float(input("Enter side a: "))
b= float(input("Enter side b: "))
c= float(input("Enter side c: "))
perimeter = a + b + c
print(perimeter)    



Lengh= float(input("Enter Lengh: "))
Width= float(input("Enter Width: "))        

area = Lengh * Width
perimeter = 2 * (Lengh + Width)
print("Area of rectangle: ", area)
print("Perimeter of rectangle: ", perimeter)


radius= float(input("Enter radius:"))
pi= 3.14    
area= pi * radius ** 2
circumference= 2 * pi * radius

print("Area of circle: ", area)
print("Circumference of circle: ", circumference)


#Calculate the slope, x-intercept and y-intercept of y = 2x -2
# 1. Datos de la ecuación y = 2x - 2
m = 2
b = -2

# 2. Cálculos
slope = m
y_intercept = m * 0 + b
x_intercept = (0 - b) / m

# 3. Resultados
print("Slope:", slope)
print("y-intercept:", y_intercept)
print("x-intercept:", x_intercept)


#Slope is (m = y2-y1/x2-x1). Find the slope and Euclidean distance between point (2, 2) and point (6,10)
x1, y1 = 2, 2
x2, y2 = 6, 10

slope = (y2 - y1) / (x2 - x1)
euclidean_distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

print("Slope:", slope)
print("Euclidean distance:", euclidean_distance)

#Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.
x = float(input("Enter x value: "))
y = x**2 + 6*x + 9

print("y =", y)

#Find the length of 'python' and 'dragon' and make a falsy comparison statement.

length_python = len('python')
length_dragon = len('dragon')
falsy_comparison = length_python > length_dragon
print("falsy_comparison:", falsy_comparison)

#Use and operator to check if 'on' is found in both 'python' and 'dragon
print('on' in 'python' and 'on' in 'dragon')
#I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence.
print('jargon' in ' I hope this course is not full of jargon.')

print(not('on' in 'python' and 'on' in 'dragon'))

python = len('python')
length_python = float(python)
str_python = str(length_python)

print(str_python)




number = float(input("Enter a number:"))
is_even = number % 2 == 0
print("Is the number even?", is_even)


#Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
floor_division = 7 // 3 
int_value_of_2_7 = int(2.7)
print("Is the floor division of 7 by 3 equal to the int converted value of 2.7?", floor_division == int_value_of_2_7)

a= type(10)
b = type ('10')
print(a == b)

print(int(9.8) == 10) 

hours = float (input("Enter hours: "))
rate_per_hour = float (input("Enter rate per hour: "))
weekly_earnings = hours * rate_per_hour
print("Your weekly earning is: ", weekly_earnings)

years = float(input("Enter number of years you have lived: "))
seconds = years * 365 * 24 * 60 * 60
print("you have lived for", seconds)


print("1 1 1 1 1\n2 1 2 4 8\n3 1 3 9 27\n4 1 4 16 64\n5 1 5 25 125")
