# Problema 9:
'''Grafica de lineas con multiples series:
- datos de entrada:
    - x=[0,1,2,3,4,5]
    - y1=[0,1,4,9,16,25]
    - y2=[0,1,2,3,4,5]
- instrucciones:
    1- crea una grafica de lineas con multiples series
    2- etiqueta los ejes como eje 'X' y eje 'Y' 
    3- añade una leyenda para cada serie'''
    
import matplotlib.pyplot as graf
x=[0,1,2,3,4,5]
y1=[0,1,4,9,16,25]
y2=[0,1,2,3,4,5]

graf.plot(x,y1, label='cuadratica')
graf.plot(x,y2, label='lineal')
graf.xlabel('Eje x')
graf.ylabel('Eje Y')
graf.legend()
graf.show()