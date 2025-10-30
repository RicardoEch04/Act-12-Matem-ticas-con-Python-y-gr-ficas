# Problema 6:
'''Grafica de barras:
- datos de entrada:
    - categorias=['A', 'B', 'C', 'D']
    - valores=[10,20,15,25]
- instrucciones:
    1- crea una grafica de barras con los datos proporcionados
    2- etiqueta los ejes como 'categorias' y 'valores' 
    3- asigna un color azul a las barras'''
    
import matplotlib.pyplot as graf
categorias=['A', 'B', 'C', 'D']
valores=[10,20,15,25]

graf.bar(categorias,valores, color='blue')
graf.xlabel('categorias')
graf.ylabel('valores')
graf.show()