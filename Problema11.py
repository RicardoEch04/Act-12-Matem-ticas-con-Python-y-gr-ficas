# Problema 11:
'''Grafica de dispersion con tamaños de puntos variables:
- datos de entrada:
    - x=[1,2,3,4,5]
    - y=[2,3,5,7,11]
    - tamaños=[20,50,80,100,150]
- instrucciones:
    1- crea una grafica de dispersion con tamaños de puntos variables
    2- etiqueta los ejes como eje 'X' y eje 'Y' '''
    
import matplotlib.pyplot as graf
x=[1,2,3,4,5]
y=[2,3,5,7,11]
tamaños=[20,50,80,100,150]
graf.scatter(x,y, s=tamaños, color='blue')
graf.xlabel('eje X')
graf.ylabel('eje Y')
graf.show()