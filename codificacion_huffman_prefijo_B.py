import operator
import numpy as np
import math
probabilidad=[]
letras_obt=[]
long_codigo=[]
longitud=[]
diccionario={}
codigosFI={}
dist_prob=[]
varianza=0
sumar_probabilidad=0
sumar_entropia=0
cuenta=1 
contador=0
letras= ('A','B','C','D','E','F','G','H',
         'I','J','K','L','M','N','O','P',
         'Q','R','S','T','U','V','W','X','Y','Z')

def codigoHuffman(raiz, arbol, codigoRaiz='', codigoDicc={}, profundidad=1, digitos=0):
  if len(raiz['right'][0]) == 1:
    codigoDicc[raiz['right'][0]] = '0'+ codigoRaiz
    digitos += (len (codigoRaiz) +1) * raiz ['right'] [1] 
  else:
    codigoDicc, digitos = codigoHuffman(arbol[raiz['right'][0]], arbol, '0'+codigoRaiz, codigoDicc, profundidad+1, digitos)
  if len(raiz['left'][0]) == 1:
    codigoDicc[raiz['left'][0]] = '1'+ codigoRaiz
    digitos += (len (codigoRaiz) +1) * raiz ['left'] [1] 
  else:
    codigoDicc, digitos = codigoHuffman(arbol[raiz['left'][0]], arbol, '1'+codigoRaiz, codigoDicc, profundidad+1, digitos)
  return codigoDicc, digitos

def entropia_probabilidad(x):
    return round((-x * np.log2(x)), 3)

simbolo = int( (input ('Digite número de símbolos de la fuente:')))
for i in range(simbolo):
   letras_obt.append(letras[i]) 
print ("Simbolos de la fuente:",letras_obt)   
for i in range((simbolo)):
  valor=eval(input("Probabalidad para el símbolo "+str(letras[i])+":"))
  sumar_probabilidad=sumar_probabilidad+valor
  probabilidad.append(valor)  
if(math.floor(sumar_probabilidad)>1 or math.floor(sumar_probabilidad)<1):
  print ("\nLa suma de la probabilidad para los simbolos no es igual uno (1)")    
else:  
  for i in range(simbolo):
    diccionario.setdefault(letras[i],probabilidad[i])
  print ("\nSimbolos y probabilidad de la fuente:")       
  print(diccionario)
  diccionario_ordenado = sorted(diccionario.items(), key=operator.itemgetter(1), reverse=True)
  print("\nSimbolos ordenados de mayor a menor probabilidad")
  for simbolos in enumerate(diccionario_ordenado):
     print("\t\t\t\t",simbolos[1][0], ':', diccionario[simbolos[1][0]])
  prob_ordenada=sorted(probabilidad, reverse=True)
  print("Tabla de etapas")
  print("===============")
  print ("Etapa ",cuenta, ":",prob_ordenada)
  cuenta=cuenta+1
  longitud=len(prob_ordenada)
  while(longitud>0):
    suma=prob_ordenada[longitud-1]+prob_ordenada[longitud-2]
    if(longitud>=2):
      del(prob_ordenada[longitud-1])
      del(prob_ordenada[longitud-2])
    longitud=longitud-2
    for i in range(longitud):
      if(suma==prob_ordenada[i] or suma>prob_ordenada[i]):
        prob_ordenada.insert(contador,suma)
        contador=0
        suma=0
        longitud=longitud+1
        print("Etapa ",cuenta,":",prob_ordenada)
        cuenta=cuenta+1
        break
      contador=contador+1
      
  codificacion = [[letras_obt[i],probabilidad[i]] for i in range(len(letras_obt))] 
  arbol = {}
  while len(codificacion)>1:
    codificacion.sort(key=lambda x:x[1])
    izq= codificacion [0] 
    der = codificacion [1] 
    if len(codificacion)>2:
      arbol[izq[0]+der[0]] = {'right':der, 'left':izq}
      codificacion = codificacion[2:]
      codificacion.append([izq[0]+der[0], izq[1]+der[1]])
    else:
      arbol['raiz'] = {'right':der, 'left':izq}
      break
  codigosIF, digitos = codigoHuffman(arbol['raiz'], arbol)
  print ('\nPalabra de código obtenida de inicio a final')
  print (codigosIF)
  print ('\nPalabra de código obtenida de final a inicio')
  for clave, valor in codigosIF.items():
    invertir = valor
    valorinvertido = invertir[::-1]
    codigosFI.setdefault(clave,valorinvertido)
  print(codigosFI)
  promedio=(digitos / sum (probabilidad))  
  print ('\nLongitud promedio de las palabra codigo:', round(promedio,3))  
  vr_entropia= np.vectorize(entropia_probabilidad)
  for suma_ent in vr_entropia(probabilidad):
      sumar_entropia=sumar_entropia+suma_ent
  print("Longitud en Bits de las palabras código:",end=" ")
  for elemento in sorted(codigosIF.items()):
    long_codigo.append(len(elemento[1]))
  print(long_codigo)    
  print ("Entropia de la fuente:",sumar_entropia)  
  print ("Eficiencia de la codificación:",round(sumar_entropia/(promedio),3))
  for i in range(len(probabilidad)):
     varianza=varianza+((probabilidad[i])* (pow((long_codigo[i]-promedio),2) ))
  print("Varianza:",round(varianza,3))
   
# inicio pregunta B
  secuencia=[]  
  secuencia=input("Dígite la secuencia transmitida:") 
  temp=""
  sec_decodificada=""
  for i in secuencia:
    temp=temp+i
    for clave,valor in codigosFI.items():
       if(temp==valor):  
         sec_decodificada=sec_decodificada+clave
         temp=""        
  print ("\nSecuencia decodificada:",sec_decodificada)   
# final pregunta B

