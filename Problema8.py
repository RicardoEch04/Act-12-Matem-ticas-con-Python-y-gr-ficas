# Problema 8:
'''Grafica de pastel:
- datos de entrada:
    - etiquetas=['manzanas', 'naranjas', 'platanos', 'uvas']
    - tamaños=[30,25,20,25]
- instruccioness:
    1- crea una grafica de pastel con los datos proporcionados
    2- asigna colores diferentes a cada segmento
    3- añade una leyenda con las etiquetas'''

import matplotlib.pyplot as graf

etiquetas=['manzanas', 'naranjas', 'platanos', 'uvas']
tamaños=[30,25,20,25]
colores=['red','orange','yellow','purple']

graf.pie(tamaños,labels=etiquetas,colors=colores)
graf.legend()
graf.show()