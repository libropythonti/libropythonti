import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from tabulate import tabulate

def entropia_probabilidad(x):
   return round((-x * np.log2(x)) , 3)
     
vr_entropia= np.vectorize(entropia_probabilidad)
vr_probabilidad = [0.08,0.12,0.14,0.20,0.22,0.24]
sumar_probabilidad=0
for suma_p in vr_probabilidad:
  sumar_probabilidad=sumar_probabilidad+suma_p
if (sumar_probabilidad>1 or sumar_probabilidad<1):    
  print("La suma de la distribucion de probabilidad debe ser igual a uno (1)..")  
else:   
  plt.plot(vr_probabilidad, vr_entropia(vr_probabilidad))
  plt.title("Entropia por símbolo")
  plt.grid(color='b', linestyle='-', linewidth=.3)
  plt.xlabel('Probabilidades por símbolo')
  plt.ylabel('Entropia por símbolo en bits')
  plt.show()
  tabla = pd.DataFrame()
  tabla['X  '] = np.round(vr_probabilidad,3)
  tabla['Y  '] = np.round(vr_entropia(vr_probabilidad),3)
  print(tabulate(tabla, headers='keys', tablefmt='fancy_grid'))
  sumar_entropia=0
  for suma_ent in vr_entropia(vr_probabilidad):
     sumar_entropia=sumar_entropia+suma_ent
  print("Valor de la entropia de la fuente en bits es:"+str(round(sumar_entropia,3)))  
  