from tabulate import tabulate
import pandas as pd
from operator import xor
import math
class Principal():
  estados=[]
  dato=[]
  estado_inicial=[]
  estado_i=[]
  estado_sgte=[]
  notacion=[]
  notacion_ini=[]
  notacion_fin=[]
  subindice = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
  salida1=[]
  salida2=[]
  dic_notacion={}
  entrada=[]
#============función principal==================================
  def principal(self):
    verdad=True
    while(verdad):
     elementos_memoria = input("Número de elementos de memoria (>=2 y <=4):")
     if(int(elementos_memoria)<2 or int(elementos_memoria)>4 ):
       print("El número de elementos debe ser >=2 y <=4") 
       verdad=True
     else:      
       for i in range(int(math.pow(2,int(elementos_memoria)+1))):
         if(i%2==0):
          self.entrada.append('0')
         else:
          self.entrada.append('1')     
       verdad=False  
       self.obtener_estados(int(elementos_memoria),self.entrada)
       self.tabla_transicion(self.entrada)  

#===========función para obtenr estados==========================
  def obtener_estados(self,elementos_memoria,entrada):
    for i in range(int(math.pow(2,elementos_memoria))):
       binario=format(i,"b") 
       if(len(binario)<2 and elementos_memoria==2):
          binario="0"+binario 
       if(len(binario)<3 and elementos_memoria==3):
           if(len(binario)<2):
             binario="00"+binario
           else: 
             binario="0"+binario   
       if(len(binario)<4 and elementos_memoria==4):
          if(len(binario)<2):
            binario="000"+binario
          if(len(binario)<3):
            binario="00"+binario
          if(len(binario)<4):
            binario="0"+binario 
       self.estados.append(binario)
  
    for i in range(len(self.estados)):
        for y in range(2):        
          self.estado_i.append(self.estados[i])
    for i in range(int(math.pow(2,elementos_memoria))):
       self.notacion.append("S"+str(i))
    for i in range(int(math.pow(2,elementos_memoria))):
       self.dic_notacion[self.estados[i]]=self.notacion[i].translate(self.subindice)  
    print("\nNotaciones:",self.dic_notacion,"\n")   
       
#============función tabla de transicion==========================
  def tabla_transicion(self,entrada):
    cta=0  
    inicial=str(self.estado_i[cta])
    for i in range(len(entrada)):
       self.dato.append(entrada[i])
       self.estado_inicial.append(inicial)             
       final=entrada[i]+str(inicial[:-1])
       self.estado_sgte.append(final)     
       buscar=inicial    
       if buscar in self.dic_notacion:         
           self.notacion_ini.append(self.dic_notacion[buscar]) 
       buscar=final    
       if buscar in self.dic_notacion:         
           self.notacion_fin.append(self.dic_notacion[buscar])    
       bandera=0
       x=len(inicial)
       while(x>0):                    
         if(bandera==0):  
          valor=xor(bool(int(entrada[i])),bool(int(inicial[-(x)])))                      
          bandera=1
         else:
          valor=xor(bool(int(valor)),bool(int(inicial[-(x)])))  
         x-=1                  
       if valor!=1:       
         self.salida1.append(0)       
       else:
         self.salida1.append(1)
       bandera=0  
       x=len(inicial)
       while(x>1):                    
         if(bandera==0):  
          valor=xor(bool(int(entrada[i])),bool(int(inicial[-(x-1)])))                      
          bandera=1
         else:
          valor=xor(bool(int(valor)),bool(int(inicial[-(x-1)])))  
         x-=1                  
       if valor!=1:       
         self.salida2.append(0)       
       else:
         self.salida2.append(1)
       cta+=1  
       if(cta<len(self.estado_i)):            
        inicial=self.estado_i[cta]   
    tabla = pd.DataFrame()
    tabla['Entrada'] = self.dato 
    tabla['Estado inicial'] = self.estado_inicial
    tabla['Notación I'] = self.notacion_ini
    tabla['Estado Siguiente'] = self.estado_sgte
    tabla['Notación F'] =self. notacion_fin  
    tabla['Salida 1'] = self.salida1 
    tabla['Salida 2'] = self.salida2
    print(tabulate(tabla, headers='keys', tablefmt='fancy_grid')) 
    self.obtener_secuencia()
  
#=========función para obtener secuencia============================
  def obtener_secuencia(self):
    verdad=True
    while(verdad):  
     nro_secuencia = input("Digite secuencia de entrada:")  
     valida=self.validar_binario(self.entrada)
     if(valida!=0):   
       verdad=True     
     else:
       verdad=False       
       self.secuencia(nro_secuencia)  
     
#=========función para validar binario============================
  def validar_binario(self,mensaje):    
      verifica=0 
      for x in range(len(mensaje)):
        if(int(mensaje[x])!=0):
          if(int(mensaje[x])!=1):           
            verifica=verifica+1  
      if(verifica!=0):
        print("Solo se deben digitar 1 o 0 como entrada de datos")      
      return verifica 

#=======función para obtener secuencias (ent- cod - est)========
  def secuencia(self,sec_entrada): 
    bandera=0
    sec_entrada=sec_entrada+'00'
    notaciones=[] 
    bit_ingreso=[]
    transicion=[]
    for sec in range(len(sec_entrada)):      
      for pos in range(len(self.dato)):
        if(bandera==0):  
          if(sec_entrada[sec]==self.dato[pos]):
            bandera+=1
            salidas=str(self.salida1[pos])+str(self.salida2[pos])+"-"
            temporal=self.notacion_fin[pos]
            notaciones.append(temporal)
            bit_ingreso.append(self.dato[pos])
            transicion.append(str(self.salida1[pos])+str(self.salida2[pos]))
            break
        else:
          if(sec_entrada[sec]==self.dato[pos] and temporal==self.notacion_ini[pos]):          
            salidas+=str(self.salida1[pos])+str(self.salida2[pos])+"-"
            temporal=self.notacion_fin[pos] 
            notaciones.append(temporal)
            bit_ingreso.append(self.dato[pos])
            transicion.append(str(self.salida1[pos])+str(self.salida2[pos]))
            break  
    tabla = pd.DataFrame()
    tabla['Bit de ingreso'] =bit_ingreso
    tabla['Palabra de salida'] = transicion  
    tabla['Transición de estados'] = notaciones  
    print(tabulate(tabla, headers='keys', tablefmt='fancy_grid'))    
  
#=======================================================
objeto=Principal()  
if __name__ == '__main__':
  objeto.principal()  