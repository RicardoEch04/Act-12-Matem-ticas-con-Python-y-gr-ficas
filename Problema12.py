# Problema 12:
'''Grafica de lineas con marcadores:
- datos de entrada:
    - x=[0,1,2,3,4,5]
    - y=[0,1,4,9,16,25]
- instrucciones:
    1- crea una grafica de lineas con marcadores en cada punto de datos
    2- etiqueta los ejes como eje 'X' y eje 'Y' 
    3- asigna un estilo de marcador especifico'''
    
import matplotlib.pyplot as graf
x=[0,1,2,3,4,5]
y=[0,1,4,9,16,25]

graf.plot(x,y, marker='o', color= 'blue')
graf.xlabel('eje X')
graf.ylabel('eje Y')
graf.show()