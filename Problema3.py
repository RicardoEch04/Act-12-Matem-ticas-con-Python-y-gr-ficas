# Problema 3: ricardo daniel echavarria rosas 2133030
'''calculo de la media, moda y mediana:
- modulo statistics
- funciones: mean, median y mode
- enunciado: realiza un scrip que capture una lista de 25 numeros enteros. utiliza las
funciones mean, median y mode para obtener su media, moda y mediana. al finalizar, imprime los resultados'''

from statistics import mean, median, mode

list=[]
for i in range(0,25):
    print('ingresa los 25 numeros para calcular su media, moda y mediana')
    i=int(input(f'ingresa el numero #{i+1} de la lista\n\t'))
    list.append(i)
    i=+1
print(f'la media es: {mean(list)}')
print(f'la mediana es: {median(list)}')
print(f'la moda es: {(mode(list))}')

