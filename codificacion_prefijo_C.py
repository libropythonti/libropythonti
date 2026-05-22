import numpy as np

codigo=[]
probabilidad=[]
longitud=[]
diccionario={}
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
if(round(sumar_probabilidad)>1 or round(sumar_probabilidad)<1):
  print ("\nLa suma de la probabilidad para los simbolos no es igual uno (1)")    
else:  
  for i in range((simbolo)):
    codigo.append(input("Palabra codigo por símbolo de "+str(letras[i])+":"))
  for i in range(simbolo):
    diccionario.setdefault(letras[i],codigo[i])
  print ("\nDiccionario de datos:",diccionario)   
  print("Distribución de probabilidad de la fuente:",probabilidad)
  print("Estructura de codificación de la fuente:",codigo)
  print("Longitud en Bits de las palabras código:",end=" ")
  for i in codigo:
    longitud.append(len(i))
    print (len(i),",", end=" ")
  print("")
# solucion B......
  secuencia=[]  
  secuencia=input("Dígite la secuencia transmitida:") 
  temp=""
  sec_decodificada=""
  for i in secuencia:
    temp=temp+i
    for x in codigo:
      if(temp==x):  
        for j in diccionario:
          if(temp==diccionario[j]):
            sec_decodificada=sec_decodificada+j
        temp=""        
  print ("\nSecuencia decodificada:",sec_decodificada)         
# solucion B......
# solucion c......  
  sumatoria=0   
  for i in longitud:
    sumatoria=sumatoria+(2**(-i))
  if(sumatoria<=1):
    print ("Cumple con la desigualdad:", sumatoria)   
  else :
    print ("NO cumple con la desigualdad:", sumatoria)   
# solucion c......  




   

