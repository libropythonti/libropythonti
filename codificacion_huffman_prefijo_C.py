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
# solucion C......  
  sumatoria=0   
  for i in longitud:
    sumatoria=sumatoria+(2**(-i))
  if(sumatoria<=1):
    print ("\nLa codificación CUMPLE con la desigualdad:", sumatoria) 
    contador=0
    for i in range(len(codigo)):
      for j in range(i+1,len(codigo)):
       if(len(codigo[i])==len(codigo[j])):
         if(codigo[i]==codigo[j]):
           contador=contador+1
       else:
         if(codigo[i]==codigo[j][0:len(codigo[i])]):
           contador=contador+1
    if (contador>0):
      print("\nLa codificación NO cumple con la condición prefijo")
      print("La estructura de codificación NO es una codificación prefijo")  
    else:
      print("\nLa codificación cumple con la condición prefijo")  
      print("La estructura de codificación es una codificación prefijo")  
  else :
    print ("\nLa codificación NO CUMPLE con la desigualdad:", sumatoria)   
# solucion C......    
        
        


   

