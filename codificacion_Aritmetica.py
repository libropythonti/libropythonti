import numpy as np
from tabulate import tabulate
def frecuencia_simbolo(cadena):
    cuenta=[]
    subcadena=""
    longitud=len(cadena)
    division=0.0
    inferior=0.0
    for j in range(len(cadena)):
        subcadena=subcadena+cadena[j]
    for caracter in ' ABCDEFGHIJKLMNOPQRSTUVWXYZÁÉÍÓÚÑ':
        if subcadena.count(caracter)>0:
           division=np.round(subcadena.count(caracter)/longitud,2)
           cuenta.append([caracter,division,inferior,inferior+division])
           inferior=np.round(inferior+division,2) 
    return cuenta

def codificacion(cadena):
    inferior=0.0
    superior=1.0
    simbolo=[]
    simbolo=frecuencia_simbolo(cadena)
    tabla_codificacion=[]
    contador=0
    while(contador<len(cadena)):
        resta=np.round(superior-inferior,10)
        for posicion in range(len(cadena)):
            if(cadena[contador]==simbolo[posicion][0]):
                superior=np.round(inferior +(resta*simbolo[posicion][3]),10) 
                inferior=np.round(inferior+(resta*simbolo[posicion][2]),10) 
                tabla_codificacion.append([simbolo[posicion][0],inferior,superior])
                break
        contador=contador+1
    print("\n\n       Tabla de Codificación")    
    print("======================================")
    print("Simbolo  Lim. Inferior   Lim. Superior") 
    print("======================================")
    for pos in range(len(tabla_codificacion)):
       print(tabla_codificacion[pos][0].ljust(9),str(tabla_codificacion[pos][1]).ljust(15),str(tabla_codificacion[pos][2]).ljust(12)) 
    print("======================================")   
    return np.round(inferior,10)

def decodificacion(n,cadena):
   simbolo=frecuencia_simbolo(cadena)
   intervalo=0.0
   contador=0
   datos=[]
   while(contador<len(cadena)):
        for posicion in range(len(cadena)):
            if(simbolo[posicion][2]<=n and n<simbolo[posicion][3]):
               intervalo=np.round(simbolo[posicion][3]- simbolo[posicion][2],30)
               n=np.round(n-simbolo[posicion][2],30)
               n=np.round(n/intervalo,30)
               datos.append([simbolo[posicion][0],np.round(simbolo[posicion][2],2),
                     np.round(simbolo[posicion][3],2),np.round(intervalo,2),n])
               break
        contador=contador+1
   print(tabulate(datos,headers=["Simbolo","Inferior","Superior","Intervalo","Decodificador"], tablefmt='fancy_grid'))     
 
def principal():
 texto=(input ('Digite texto a codificar y decodificar:')).upper()
 if(len(texto)>15):
   print ("\nEl texto debe contener maximo 15 caracteres")
   texto=(input ('Digite texto a codificar y decodificar:')).upper()
 
 print("\n          Tabla de Simbolos con limites e intervalo")
 simbolos=frecuencia_simbolo(texto)  
 print(tabulate(simbolos,headers=["Simbolo","Lim. Superior","Lim. Inferior","Intervalo"],tablefmt='fancy_grid'))
 numero_cod=codificacion(texto)
 print ("\nNumero correspondiente a la codificacion de la cadena: ",numero_cod)  
 print ("\nLa decodificacion correspondiente es: ")
 decodificacion(numero_cod,texto)
principal()                   
            

