import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from tabulate import tabulate

def cantidad_informacion(x):
    return round((np.log(1/x))/np.log(4),3)

simbolo = np.vectorize(cantidad_informacion)
probabilidad = np.linspace(0.08, 0.92, 20)
plt.plot(probabilidad, simbolo(probabilidad))
plt.title("Cantidad de información por símbolo")
plt.grid(color='b', linestyle='-', linewidth=.3)
plt.xlabel(r'Probabilidades $p(x)$')
plt.ylabel(r'$I(x) = log(1/p(x))/log_4$ - Quads')
plt.show()
tabla = pd.DataFrame()
tabla['X  '] = np.round(probabilidad,3)
tabla['Y  '] = np.round(simbolo(probabilidad),3)
print(tabulate(tabla, headers='keys', tablefmt='fancy_grid'))
