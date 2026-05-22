import numpy as np
from tabulate import tabulate
import random
letras= ('A','B','C','D','E','F','G','H',
         'I','J','K','L','M','N','O','P',
         'Q','R','S','T','U','V','W','X','Y','Z')
subindice = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
matriz=[]
vector_aleatorios=[]
def generarmatriz(filas,columnas):
  contador=0
  while contador<filas:
    limite=1.0
    suma=0
    cuenta=0
    aleatorios=[]
    while cuenta<columnas-1:
      valor=np.round(random.uniform(0, limite),6)
      aleatorios.append(valor)
      suma+= valor
      limite=1-suma
      cuenta+=1
    aleatorios.append(np.round(1-suma,6)) 
    vector_aleatorios.append(aleatorios) 
    contador+=1
  return vector_aleatorios

def imprimir(filas,columnas,matriz,probabilidad):
   numeros=np.array(matriz)
   numeros.reshape((filas,columnas))
   print("\n","Matriz de transición de Probabilidades")
   print(tabulate(numeros.tolist(), tablefmt='fancy_grid'),"\n")   
   sumaproductos=0
   imprimirspr=""
   imprimirtspr=""
   imprimirf=""
   totalsumaproductos=0
   for x in range(columnas):
     sumaproductos=0
     imprimirspr=""
     for y in range(filas):
       producto=np.round(numeros[y][x] *probabilidad[y],6) 
       formato="P(x"+str(y)+",y"+str(x)+")="
       print(formato.translate(subindice),end="")
       print(str(numeros[y][x]).ljust(8)," * ", str(probabilidad[y]).ljust(4)," = ",str(producto).ljust(7) )
       imprimirspr=imprimirspr+str(producto).ljust(8)+"+"
       sumaproductos=sumaproductos+producto
     imprimirtspr=imprimirtspr+str(np.round(sumaproductos,6))+"+"
     formato="P(y"+str(x)+")="
     print(formato.translate(subindice),end="")
     print(imprimirspr[:-1]," =",np.round(sumaproductos,6),'\n') 
     imprimirf=imprimirf+formato[:-1]+"+"
     totalsumaproductos=totalsumaproductos+np.round(sumaproductos,6) 
   print(imprimirf[:-1].translate(subindice),"=",imprimirtspr[:-1]," =",np.round(totalsumaproductos,6)) 
   
def principal():
  probabilidad=[]   
  sumar_probabilidad=0  
  verdad=True
  entrada = int( (input ('Digite el número de entradas:')))
  print ("Entradas:",letras[0:entrada:1])
  while(verdad):
    for i in range((entrada)):
      valor=eval(input("Probabilidad para la entrada "+str(letras[i])+":"))
      sumar_probabilidad=sumar_probabilidad+valor
      probabilidad.append(valor)
    if(sumar_probabilidad>1 or sumar_probabilidad<1):
       print ("\nLa suma de la probabilidad para las entradas no es igual uno (1)")
       verdad=True
       probabilidad=[] 
       sumar_probabilidad=0  
    else:
       verdad=False  
  salida = int( (input ('Digite el número de salidas:'))) 
  matriz=generarmatriz(entrada,salida)
  imprimir (entrada,salida,matriz,probabilidad)  
 
principal()  
      



  
 

   

