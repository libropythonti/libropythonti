import numpy as np
from tabulate import tabulate
subindice = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
dist_probabilidad=[]
entropiasES=[]
suma_entropia_conjunta=[]
entropia_conjunta=[]
  
#=========suma distribucion prob=======================
def suma_dist_prob(valores, entrada,salida):
   print("======================================") 
   print("\nDistribución de probabilidad (X,Y)")
   for x in range(int(entrada)):
     sumavalores=0  
     for y  in range(int(salida)):
       sumavalores=np.round(sumavalores+valores[x][y],4)
     imprimir=""
     formato="P(x"+str(x)+")="    
     dist_probabilidad.append(sumavalores)
     imprimir=imprimir+str(sumavalores).ljust(6)+"+"
     print(formato.translate(subindice),imprimir[:-1])       
   for x in range(int(salida)):
     sumavalores=0  
     for y  in range(int(entrada)):
       sumavalores=np.round(sumavalores+valores[y][x],4)
     imprimir=""
     formato="P(y"+str(x)+")="    
     dist_probabilidad.append(sumavalores)
     imprimir=imprimir+str(sumavalores).ljust(6)+"+"
     print(formato.translate(subindice),imprimir[:-1]) 
  
#==================entropias de entrada y de salida=============
def entropias_ES():
   print("======================================") 
   print("\nEntropias entrada y de salida del sistema")
   sumah_x=0       
   sumah_y=0
   for x in range(len(dist_probabilidad)):
     if(x<len(dist_probabilidad)/2):
       sumah_x=sumah_x+(dist_probabilidad[x]* np.log2(1/dist_probabilidad[x]))       
     else:                   
       sumah_y=sumah_y+(dist_probabilidad[x]* np.log2(1/dist_probabilidad[x])) 
   entropiasES.append(sumah_x)    
   entropiasES.append(sumah_y)
   print("H(X)=",np.round(sumah_x,8), " bits")
   print("H(Y)=",np.round(sumah_y,8), " bits")

#=======entropias conjunta - condicionales - inf mutua=================
def entropia_conj_cond(valores_prob):
   print("======================================") 
   print("\nEntropia conjunta del sistema")
   sumah_xy=0
   for x in range(len(valores_prob)):
     sumah_xy=sumah_xy+(valores_prob[x]*np.log2(1/valores_prob[x])) 
   suma_entropia_conjunta.append(sumah_xy)
   print("H(X,Y)=",np.round(sumah_xy,8), " bits") 
   print("======================================")
   print("\nEntropias condicionales del sistema")
   entropia_conjunta.append(np.round(sumah_xy-entropiasES[0],8))
   entropia_conjunta.append(np.round(sumah_xy-entropiasES[1],8))
   print("H(Y|X)=",np.round(entropia_conjunta[0],8))
   print("H(X|Y)=",np.round(entropia_conjunta[1],8))
   print("======================================")
   print("\nLa información mutua del sistema")
   print("I(X,Y)=",np.round(entropiasES[0]-(entropia_conjunta[1]),8))
   print("I(Y,X)=",np.round(entropiasES[1]-(entropia_conjunta[0]),8)) 
   
#=======capacidad de canal=================   
def capacidad_de_canal(entropia_conjunta,entrada):
   print("======================================") 
   print("\nCapacidad de Canal del sistema")
   ent_max=np.round(suma_entropia_conjunta[0]-(entrada*(1/entrada)*np.log2(entrada)),8)
   print("\tEntropia condicional H(X,Y)-H(Y):", np.round(ent_max,8), " bits")    
   inf_mutua_ent_sal=np.round(entrada*(1/entrada)*np.log2(entrada)-ent_max,8)
   print("\tInf. mutua maxima con respecto a la entrada:", end="")
   print("I(X,Y)= H(X)- H(X|Y)=",inf_mutua_ent_sal, " bits")    
   print("\tInf. mutua maxima con respecto a la salida:", end="")
   print("I(X,Y)= H(Y)- H(Y|X)=",inf_mutua_ent_sal, " bits") 
   print("\tLa Capacidad del canal es:", inf_mutua_ent_sal," bits/transmisión")   
   
#===================Principal==================================     
def principal():
  probabilidad=[]  
  sumar_probabilidad=0  
  verdad=True
  entrada = int( (input ('Dígite el número de entradas (X):')))
  salida = int( (input ('Dígite el número de salidas (Y):'))) 
  print("======================================")
  print("Probabilidades conjuntas del sistema")
  x=y=0
  while(verdad):
    for i in range((entrada*salida)):
      formato="P(x"+str(x)+",y"+str(y)+")="
      valor=eval(input(formato.translate(subindice)))
      sumar_probabilidad=sumar_probabilidad+valor
      probabilidad.append(valor)
      y=y+1
      if(entrada==salida):
        if(y>=entrada):
          y=0
          x=x+1 
      else:    
         if(entrada<salida):
          if(y>entrada):
            y=0
            x=x+1 
         else:
          if(y>=salida):
            y=0
            x=x+1             
    if(sumar_probabilidad>1 or sumar_probabilidad<1):
       print ("\nLa suma de la probabilidad no es igual uno (1)")
       verdad=True
       probabilidad=[] 
       sumar_probabilidad=0 
       x=y=0
    else:
       verdad=False    
  matriz = np.array(probabilidad)
  valores_prob = matriz.reshape(entrada, salida)  
  print("\nMatriz de probabilidades conjuntas del sistema")  
  print(tabulate(valores_prob.tolist(), tablefmt='fancy_grid')) 
  suma_dist_prob(valores_prob, entrada,salida)   
  entropias_ES()    
  entropia_conj_cond(probabilidad) 
  capacidad_de_canal (entropia_conjunta,entrada )    
  
#===================llamado a la función principal()===================
principal()  
      



  
 

   

