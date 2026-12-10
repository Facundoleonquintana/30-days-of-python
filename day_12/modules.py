#Escribe una función que genere un random_user_id de seis caracteres/dígitos.

import random

def generate_random_user_id():
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    user_id = ""

    for _ in range(6):
        user_id += random.choice(chars)

    return user_id

print(generate_random_user_id())

#Modifica la tarea anterior. Declara una función llamada user_id_gen_by_user. No acepta argumentos, pero pide dos entradas: una es la cantidad de caracteres por ID y la otra es cuántos IDs generar.

def user_id_gen_by_user():
    num_chars = int(input("Ingrese la cantidad de caracteres por ID: "))
    num_ids = int(input("Ingrese cuántos IDs generar: "))
    
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    user_ids = []

    for _ in range(num_ids):
        user_id = ""
        for _ in range(num_chars):
            user_id += random.choice(chars)
        user_ids.append(user_id)

    return user_ids

print(user_id_gen_by_user())


#Escribe una función llamada rgb_color_gen. Debe generar un color RGB (cada valor en el rango 0-255)
def rgb_color_gen():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    
    return f"rgb({r},{g},{b})"

print(rgb_color_gen())
# rgb(125,244,255) - la salida debe estar en este formato

#Escribe una función list_of_hexa_colors que devuelva una lista con cualquier cantidad de colores hexadecimales (seis dígitos hexadecimales después de #; el sistema hex usa 0-9 y a-f).
def list_of_hexa_colors(num_colors):
    hex_colors = []
    for _ in range(num_colors):
        color = "#" + ''.join(random.choices('0123456789abcdef', k=6))
        hex_colors.append(color)
    return hex_colors

print(list_of_hexa_colors(5))

#Escribe una función list_of_rgb_colors que devuelva una lista con cualquier cantidad de colores RGB.
def list_of_rgb_colors(num_colors):
    rgb_colors = []
    for _ in range(num_colors):
        rgb_colors.append(rgb_color_gen())# esta parametro ya esta definido en la funcion rgb_color_gen
    return rgb_colors

print(list_of_rgb_colors(5))


#Escribe una función generate_colors que pueda generar cualquier cantidad de colores hexadecimales o RGB.
def generate_colors(color_type, num_colors):
    if color_type == "hexa":
        return list_of_hexa_colors(num_colors)
    elif color_type == "rgb":
        return list_of_rgb_colors(num_colors)
    else:
        return "Tipo de color no válido. Use 'hexa' o 'rgb'."
print(generate_colors('hexa', 3)) # ['#a3e12f','#03ed55','#eb3d2b']
print(generate_colors('hexa', 1)) # ['#b334ef']
print(generate_colors('rgb', 3))  # ['rgb(5, 55, 175','rgb(50, 105, 100','rgb(15, 26, 80']
print(generate_colors('rgb', 1))  # ['rgb(33,79, 176)']

#Llama a tu función shuffle_list, que recibe una lista y devuelve la lista mezclada.
def shuffle_list(lst):
    random.shuffle(lst)
    return lst

my_list = [1, 2, 3, 4, 5]
print(shuffle_list(my_list))

#Escribe una función que devuelva una lista de siete números aleatorios únicos en el rango 0-9.
import random

def unique_random_numbers():
    lista = []
    while len(lista) < 7:
        num = random.randint(0, 9)
        if num not in lista:
            lista.append(num)
    return lista

print(unique_random_numbers())


