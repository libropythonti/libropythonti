import numpy as np
from tabulate import tabulate
subindice = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
matriz=[]
vector=[]
valores=[]
def generarmatriz(filas,prob_error,prob_acierto):
  contador=0
  while contador<filas:
     valores=[]     
     if(contador==0):
       valores.append(float(prob_acierto))
       valores.append(float(prob_error))
       vector.append(valores)
     else:
       valores.append(float(prob_error))
       valores.append(float(prob_acierto))
       vector.append(valores)
     contador+=1
  return vector

def imprimir(filas,columnas,matriz,probabilidad):
   numeros=np.array(matriz)
   numeros.reshape((filas,columnas))
   print("\n","Matriz de transición")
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
       print(str(np.round(numeros[y][x],1)).ljust(3)," * ", str(probabilidad[y]).ljust(3)," = ",str(producto).ljust(3))
       imprimirspr=imprimirspr+str(producto).ljust(4)+"+"
       sumaproductos=sumaproductos+producto
     imprimirtspr=imprimirtspr+str(np.round(sumaproductos,3))+"+"
     formato="P(y"+str(x)+")="
     print(formato.translate(subindice),end="")
     print(imprimirspr[:-1]," =",np.round(sumaproductos,3),'\n') 
     imprimirf=imprimirf+formato[:-1]+"+"
     totalsumaproductos=totalsumaproductos+np.round(sumaproductos,3) 
   print(imprimirf[:-1].translate(subindice),"=",imprimirtspr[:-1]," =",np.round(totalsumaproductos,3)) 
   
def principal():
  probabilidad=[] 
  sumar_probabilidad=0  
  verdad=True
  while(verdad):
    probabilidad_error = (input ('Digite la probabilidad de error (Pe):'))
    if(float(probabilidad_error)>1.0 or float(probabilidad_error)<=0.0):
       print ("\nLa probabilidad de error debe ser mayor o igual que cero y menor que uno (1)")
       verdad=True
    else:
       verdad=False 
  probabilidad_acierto=1-float(probabilidad_error)
  print ("La probabilidad de acierto (Pa) es:",np.round(probabilidad_acierto,1))
  verdad=True
  while(verdad):
    for i in range((2)):
      valor=eval(input("Probabilidad "+str([i])+":"))
      sumar_probabilidad=sumar_probabilidad+valor
      probabilidad.append(valor)
    if(sumar_probabilidad>1 or sumar_probabilidad<1):
       print ("\nLa suma de las probabilidades no es igual uno (1)")
       verdad=True
       probabilidad=[] 
       sumar_probabilidad=0  
    else:
       verdad=False  
  matriz=generarmatriz(2,probabilidad_error,probabilidad_acierto)
  imprimir (2,2,matriz,probabilidad)  
 
principal()  
      



  
 

   

