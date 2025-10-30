# Problema 10
'''Grafica de barras con colores personalizados:
- datos de entrada:
    - categorias=['A', 'B', 'C', 'D']
    - valores=[10,20,15,25]
    - colores=['red', 'blue', 'greeen', 'purple']
- instrucciones:
    1- crea una grafica de barras de colores personalizados para cada barra
    2- etiqueta los ejes como 'categorias' y 'valores' '''
    
import matplotlib.pyplot as graf

categorias=['A', 'B', 'C', 'D']
valores=[10,20,15,25]
colores=['red', 'blue', 'green', 'purple']

graf.bar(categorias,valores,color=colores)
graf.xlabel(categorias)
graf.ylabel(valores)
graf.show()