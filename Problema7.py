# Problema 7: 
'''Grafica de barras horizontales:
- datos de entrada:
    - categorias=['A', 'B', 'C', 'D']
    - valores = [10,20,15,25]
- instrucciones:
    1- crea una grafica de barras horizontales con los datos proporcionados
    2- etiqueta los ejes como 'valores' y 'categorias'
    3- asigna un color verde alas barras'''

import matplotlib.pyplot as graf
categorias=['A', 'B', 'C', 'D']
valores = [10,20,15,25]
graf.barh(categorias,valores, color='green')
graf.xlabel('valores')
graf.ylabel('categorias')
graf.show()