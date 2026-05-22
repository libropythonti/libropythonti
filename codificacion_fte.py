import numpy as np
import pandas as pd
from tabulate import tabulate
import matplotlib.pyplot as plt
import math
codigo=[]
probabilidad=[]
sumar_probabilidad=0
letras= ('A','B','C','D','E','F','G','H',
         'I','J','K','L','M','N','O','P',
         'Q','R','S','T','U','V','W','X','Y','Z')
def entropia_probabilidad(x):
    return round((-x * np.log2(x)), 3)
  
simbolo = int( (input ('Digite número de símbolos de la fuente:')))
print ("Simbolos de la fuente:",letras[0:simbolo:1])
for i in range((simbolo)):
    valor=eval(input("Probabalidad para el símbolo "+str(letras[i])+":"))
    sumar_probabilidad=sumar_probabilidad+valor
    probabilidad.append(valor)
if(math.ceil(sumar_probabilidad)>1 or math.ceil(sumar_probabilidad)<1):
  print(sumar_probabilidad)  
  print ("\nLa suma de la probabilidad para los simbolos no es igual uno (1)")
else:
  for i in range((simbolo)):
    codigo.append(input("Palabra código por símbolo de "+str(letras[i])+":"))
  print("\nDistribución de probabilidad de la fuente:",probabilidad)
  print("Estructura de codificación de la fuente:",codigo)
  print("Longitud en Bits de las palabras código:",end=" ")
  for i in codigo:
    print (len(i),",", end=" ")
  print("")    
  vr_entropia= np.vectorize(entropia_probabilidad) 
  tabla = pd.DataFrame()
  tabla['X  '] = np.round(probabilidad,3)
  tabla['Y  '] = np.round(vr_entropia(probabilidad),3)
  print(tabulate(tabla, headers='keys', tablefmt='fancy_grid'))
  sumar_entropia=0
  for suma_ent in vr_entropia(probabilidad):
    sumar_entropia=sumar_entropia+suma_ent
  print ("Entropia de la fuente:",round(sumar_entropia,2))
  long_prom=0
  r=0
  for i in codigo:
    long_prom=long_prom+(len(i)*probabilidad[r])
    r=r+1
  print ("Longitud promedio de las palabras código:",round(long_prom,3))
  print ("Eficiencia de la codificación:",round(sumar_entropia/long_prom,3))  
  plt.plot(probabilidad, vr_entropia(probabilidad))
  plt.title("Entropia por símbolo de la fuente")
  plt.grid(color='b', linestyle='-', linewidth=.3)
  plt.xlabel('Probabilidad por símbolo')
  plt.ylabel('Entropia en simbolo')
  plt.show()
