# Problema 13:
'''Grafica de barras con etiquetas de datos:
- datos de entrada:
    - categorias= ['A', 'B', 'C', 'D']
    - valores=[10,20,15,25]
- instrucciones:
    1- crea una grafica de barras con etiquetas de datso encima de cada barra
    2- etiqueta los ejes como 'categorias' y 'valores' '''
    
import matplotlib.pyplot as graf

categorias= ['A', 'B', 'C', 'D']
valores=[10,20,15,25]

grafica=graf.bar(categorias,valores,color='blue')
graf.xlabel('Categorias')
graf.ylabel('valores')
graf.bar_label(grafica, padding=3)
graf.show()