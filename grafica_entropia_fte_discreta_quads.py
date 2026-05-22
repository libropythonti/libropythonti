import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from tabulate import tabulate
def entropia_probabilidad(x):
    """Devuelve la entropia de una probabilidad de dos posibilidades"""
    if x==0 or x==1:
      return 0.0
    else:
         return round((-x * (np.log(x))/np.log(4))             
                      + (-(1 - x ) *( np.log((1 - x)))/np.log(4))
                      , 3)

vr_entropia= np.vectorize(entropia_probabilidad)
vr_probabilidad = np.linspace(0, 1, 11)
plt.plot(vr_probabilidad, vr_entropia(vr_probabilidad))
plt.title("Entropia para 2 símbolos con probabilidad p y 1-p")
plt.grid(color='b', linestyle='-', linewidth=.3)
plt.xlabel('Probabilidades por símbolo')
plt.ylabel('Entropia en Quads')
plt.show()
tabla = pd.DataFrame()
tabla['X  '] = np.round(vr_probabilidad,3)
tabla['Y  '] = np.round(vr_entropia(vr_probabilidad),3)
print(tabulate(tabla, headers='keys', tablefmt='fancy_grid'))
