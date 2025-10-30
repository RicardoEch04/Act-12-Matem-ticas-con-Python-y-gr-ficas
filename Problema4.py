# Problema 4: ricardo daniel echavarria rosas 2133030
'''definicion de una funcion matematica:
-modulo: sympy
- funciones: symbols, fuction, limit, derivative
- enunciado: dada la funcion x**2 + 3*x+2, usa sympy para definirla y evaluar
su limite acorde a un dato flotante dado por el usuario e imprimelo. despues, calcula su derivada e imprimela'''

from sympy import symbols, Function, limit, diff
x = symbols('x')
funcion= x**2 + 3*x +2
a = float(input('ingresa el valor que tiende a x: \n\t'))
print(round(limit(funcion,x,a), 2)) # profe no entiendo por que no jala el round :p
print(diff(funcion, x))
