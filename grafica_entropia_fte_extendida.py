import itertools as iteradores
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from tabulate import tabulate

def entropia_probabilidad(x):
    return round((-x * np.log2(x)) , 3)
  
fuente = [0,1,2]
probabilidad=[0.2,0.3,0.5]
fte_extendida=list(iteradores.product(fuente,fuente))
print("Símbolos de la fuente extendida de orden 3")
print(fte_extendida)
tamano=np.shape(fte_extendida)
print("Tamaño del alfabeto de la fuente extendida:"+str(tamano))
producto=1
entropia_fte_extendida=0
nueva_dist_probabilidad=[]
for i in range(0,9):
  for j in range(0,2):
    if(fte_extendida[i][j]==0):
       producto=producto*probabilidad[0]
    elif (fte_extendida[i][j]==1): 
       producto=producto*probabilidad[1]       
    else:
       producto=producto*probabilidad[2]
  nueva_dist_probabilidad.append(round(producto,3))    
  entropia_fte_extendida=entropia_fte_extendida+(producto*np.log2(1/producto))
  producto=1
print("Distribución de probabilidad de la fuente extendida")  
print(nueva_dist_probabilidad)
vr_entropia= np.vectorize(entropia_probabilidad)   
tabla = pd.DataFrame()
tabla['X  '] = np.round(probabilidad,3)
tabla['Y  '] = np.round(vr_entropia(probabilidad),3)
print(tabulate(tabla, headers='keys', tablefmt='fancy_grid'))
sumar_entropia=0
for suma_ent in vr_entropia(probabilidad):
  sumar_entropia=sumar_entropia+suma_ent
print("Valor de la entropia de la fuente en bits es:"+str(round(sumar_entropia,3)))  
plt.plot(probabilidad, vr_entropia(probabilidad))
plt.title("Entropia para 3 símbolos con probabilidad")
plt.grid(color='b', linestyle='-', linewidth=.3)
plt.xlabel('Probabilidades por símbolo')
plt.ylabel('Entropia por símbolo en Bits')
plt.show()
tabla = pd.DataFrame()
tabla['X  '] = np.round(nueva_dist_probabilidad,3)
tabla['Y  '] = np.round(vr_entropia(nueva_dist_probabilidad),3)
print(tabulate(tabla, headers='keys', tablefmt='fancy_grid')) 
print("Valor de la entropia de la fuente extendida en bits:"+str(round(sumar_entropia*2,3))) 
plt.plot(nueva_dist_probabilidad, vr_entropia(nueva_dist_probabilidad))
plt.title("Entropia de la fuente extendida para 9 símbolos")
plt.grid(color='b', linestyle='-', linewidth=.3)
plt.xlabel('Probabilidades por símbolo')
plt.ylabel('Entropia por símbolo en Bits')
plt.show()


#print("Entropia de la fuente extendida en Bits es:"+str(round(entropia_fte_extendida,3)))






