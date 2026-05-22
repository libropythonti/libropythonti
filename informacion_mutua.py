import numpy as np
from tabulate import tabulate
import random
letras= ('A','B','C','D','E','F','G','H',
         'I','J','K','L','M','N','O','P',
         'Q','R','S','T','U','V','W','X','Y','Z')
subindice = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
matriz=[]
vector_aleatorios=[]
probabilidad_marginal=[]
valores_prob_conjunta=[]
numeros=0
entropias=[]

#============generar matriz===============================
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

#==========prob conjuntas==================
def prob_conjuntas(filas,columnas,numeros,probabilidad):
  print("======================================")
  print("\n","Matriz de transición de Probabilidades")
  print(tabulate(numeros.tolist(), tablefmt='fancy_grid'),"\n") 
  print("Probabilidades conjuntas del sistema")
  for x in range(filas):
    probabilidad_conjunta=[]
    for y in range(columnas):
      producto=np.round(numeros[x][y] *probabilidad[x],10) 
      formato="P(x"+str(x)+",y"+str(y)+")="
      print(formato.translate(subindice),end="")
      print(str(numeros[x][y]).ljust(6)," * ", str(probabilidad[x]).ljust(3)," = ",str(producto).ljust(6))
      probabilidad_conjunta.append(producto)
    valores_prob_conjunta.append(probabilidad_conjunta)
   
#=========prob marginal=======================
def prob_marginal(filas,columnas,numeros,probabilidad):
   print("\nDistribución de probabilidad marginal")
   for x in range(columnas):
     formato="P(y"+str(x)+")="
     sumaproductos=0
     imprimir=""
     for y in range(filas):
      producto=np.round(numeros[y][x] *probabilidad[y],10)
      sumaproductos=sumaproductos+producto
      imprimir=imprimir+str(producto).ljust(6)+"+"
     print(formato.translate(subindice),end="")
     print(imprimir[:-1]," =",np.round(sumaproductos,6)) 
     probabilidad_marginal.append(sumaproductos)   
     
#==================H(Y)=====================
def entropia_cond_HY(filas,columnas,numeros,probabilidad):
   print("\nEntropia a la salida del sistema H(Y)")
   h_y=0
   imprimir=""    
   for x in range(columnas):
     sumaproductos=0       
     for y in range(filas):        
      producto=np.round(numeros[y][x] *probabilidad[y],10)
      sumaproductos=sumaproductos+producto
      temporal=np.round(sumaproductos*np.log2(1/sumaproductos),10) 
     h_y=h_y+temporal
     imprimir=imprimir+str(temporal).ljust(6)+"+"    
   print("H(Y)=",imprimir[:-1]," =",np.round(h_y,6), " bits")
   entropias.append(np.round(h_y,6))

#=================H(X)====================================
def entropia_cond_HX(filas,columnas,probabilidad):
   print("\nEntropia a la entrada del sistema H(X)")
   h_x=0
   imprimir="" 
   for y in range(filas):
     temporal=np.round(probabilidad[y]*np.log2(1/probabilidad[y]),10) 
     h_x=h_x+temporal
     imprimir=imprimir+str(temporal).ljust(6)+"+"    
   print("H(X)=",imprimir[:-1]," =",np.round(h_x,6), " bits")   
   entropias.append(np.round(h_x,6))

#=================H(X,Y)====================================
def entropia_cond_HXY(filas,columnas,numeros,probabilidad):
   print("\nEntropia conjunta del sistema H(X,Y)")
   h_x_y=0
   imprimir=""
   for x in range(filas):
     for y in range(columnas):
       producto=np.round(numeros[x][y] *probabilidad[x],10) 
       temporal=np.round(producto*np.log2(1/producto),10) 
       h_x_y=h_x_y+temporal
       imprimir=imprimir+str(temporal).ljust(6)+"+"  
   print("H(X,Y)=",imprimir[:-1]," =",np.round(h_x_y,6), " bits")     
   entropias.append(np.round(h_x_y,6))

#=================H(Y|X)====================================
def entropia_cond_H_YX(filas,columnas,numeros,probabilidad):  
   print("\nEntropia condicional del sistema de la salida dada la entrada H(Y|X)")
   h_xy=0
   imprimir=""
   for x in range(filas):
     for y in range(columnas):
       producto=np.round(numeros[x][y] *probabilidad[x],10) 
       temporal=np.round(producto*np.log2(1/numeros[x][y]),10) 
       h_xy=h_xy+temporal
       imprimir=imprimir+str(temporal).ljust(6)+"+"  
   print("H(Y|X)=",imprimir[:-1]," =",np.round(h_xy,6), " bits")    
   entropias.append(np.round(h_xy,6))

#=================Probabilidades condicionales(x,y)====================================
def prob_condicional(filas,columnas):
   print("\nProbabilidades condicionales de la entrada dada la salida")
   numeros=np.array(valores_prob_conjunta)
   numeros.reshape((filas,columnas))   
   sumatodo=0
   imprimirt=""
   for x in range(filas):
     imprimir=""
     for y in range(columnas):
       division=numeros[x][y]/(probabilidad_marginal[y])
       imprimir=str(np.round(numeros[x][y],4)).ljust(4)+"/"\
           +str(np.round(probabilidad_marginal[y],4)).ljust(4)+"="+str(np.round(division,4))
       formato="P(x"+str(x)+"|y"+str(y)+")="                        
       print(formato.translate(subindice),end="")
       print(imprimir)       
       sumatodo=sumatodo+np.round(numeros[x][y]*np.log2(1/division),10)
       imprimirt=imprimirt+str(np.round(numeros[x][y]*np.log2(1/division),6))+"+"
   print("\nEntropia condicional del sistema de la entrada dada la salida")    
   print("H(X|Y)="+imprimirt[:-1],"=",np.round(sumatodo,6)) 
   entropias.append(np.round(sumatodo,6))
   
#===================Entropias==================================   
def informacion_mutua():
  print("\nEntropias obtenidas:",np.round(entropias,6))
  print("\nInformación mutua del sistema")
  i_x_y=np.round(entropias[0]-entropias[3],6)
  print("I(Y,X)=H(Y)-H(Y│X)):"+str(np.round(entropias[0],6))+"-"+str(np.round(entropias[3],6))+"="+str(np.round(i_x_y,6)))
  i_x_y=np.round(entropias[2]-entropias[1],6)
  print("\nEntropía condicional de la salida dada la entrada")
  print("H(Y│X)=H(X,Y)-H(X)="+str(np.round(entropias[2],6))+"-"+str(np.round(entropias[1],6))+"="+str(np.round(i_x_y,6)))
  print("\nInformación mutua del sistema calculando la entropía condicional de la salida dada la entrada")
  ixy=np.round(entropias[0]-i_x_y,6)
  print("I(Y,X)=H(Y)-H(Y│X)= ",str(np.round(entropias[0],6))+"-"+str(np.round(i_x_y,6))+"="+ str(np.round(ixy,6))) 
  propiedad1=np.round(entropias[1]-entropias[4],6)
  print("Comprobando la propiedad 1:",str(np.round(entropias[1],6))+"-"+str(np.round(entropias[4],6))+"="+ str(np.round(propiedad1,6))) 
  propiedad3=np.round(entropias[0]+entropias[1]-entropias[2],6)
  print("Comprobando la propiedad 3:",str(np.round(entropias[1],6))+"+"+str(np.round(entropias[0],6)) +"-"+str(np.round(entropias[2],6))+"="+ str(np.round(propiedad3,6))) 
  
#===================Principal==================================     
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
  numeros=np.array(matriz)
  numeros.reshape((entrada,salida))
  prob_conjuntas (entrada,salida,numeros,probabilidad)  
  prob_marginal (entrada,salida,numeros,probabilidad)    
  entropia_cond_HY (entrada,salida,numeros,probabilidad)    
  entropia_cond_HX (entrada,salida,probabilidad) 
  entropia_cond_HXY (entrada,salida,numeros,probabilidad)  
  entropia_cond_H_YX(entrada,salida,numeros,probabilidad)  
  prob_condicional (entrada,salida)
  informacion_mutua() 
principal()  
      



  
 

   

