# Problema 5: ricardo daniel echavarria rosas 2133030
'''grafica(plot):
- datos de entrada:
- x=[1,2,3,4,5]
- y=[2,3,5,7,11]
- instrucciones:
    1- crea una grafica de puntos con los datos proporcionados
    2- etiqueta los ejes como eje X y eje Y
    3- asigna un color rojo a los puntos'''
    
import matplotlib.pyplot as graf
x=[1,2,3,4,5]
y=[2,3,4,7,11]

graf.scatter(x,y, color='red')
graf.xlabel('eje X')
graf.ylabel('eje Y')
graf.show()
