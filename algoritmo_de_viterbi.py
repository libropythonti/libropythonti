import math
from tabulate import tabulate
import pandas as pd
from operator import xor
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
  iteracion=0
  longitud=0
  metricas=[]  
  notaciones_codificadas=[]  
  iteraciones=[] 
  estados_prg=['S₀', 'S₂', 'S₁', 'S₃'] 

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
    tabla['Notación F'] = self.notacion_fin  
    tabla['Salida 1'] = self.salida1 
    tabla['Salida 2'] = self.salida2
    print(tabulate(tabla, headers='keys', tablefmt='fancy_grid'))  
    self. verificar_palabra_codificada(self.salida1,self.salida2,self.notacion_ini,self.notacion_fin)
  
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
  def validar_binario(self, mensaje):    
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
    sec_entrada=sec_entrada
    notaciones=[] 
    for sec in range(len(sec_entrada)):      
      for pos in range(len(self.dato)):
        if(bandera==0):  
          if(sec_entrada[sec]==self.dato[pos]):
            bandera+=1
            salidas=str(self.salida1[pos])+str(self.salida2[pos])+"-"
            temporal=self.notacion_fin[pos]
            notaciones.append(temporal)
            break
        else:
          if(self.sec_entrada[sec]==self.dato[pos] and temporal==self.notacion_ini[pos]):          
            salidas+=str(self.salida1[pos])+str(self.salida2[pos])+"-"
            temporal=self.notacion_fin[pos] 
            notaciones.append(temporal)
            break
 
#=======================================================
  def verificar_palabra_codificada(self,salida1,salida2,notacion_ini,notacion_fin):
    verdad=True  
    while(verdad):
      secuencia = input("Secuencia codificada a analizar:")    
      longitud=len(secuencia)
      if(longitud%2!=0):
        print("La longitud no es un número par:", longitud) 
        verdad=True       
      else:
        verdad=False
        valida=self.validar_binario(secuencia)
        if(valida!=0):   
          verdad=True     
        else:
          verdad=False 
  #primera iteracion      
    bit_sec=secuencia[:2]    
    datos=[0,1]
    iteracion=1  
    for x in range(len(datos)):
       posicion=0  
       if(str(bit_sec[0])!=str(salida1[x])):
         posicion+=1  
         self.iteraciones.append(iteracion)
       if(str(bit_sec[1])!=str(salida2[x])):
         posicion+=1 
         self.iteraciones.append(iteracion)
       self.notaciones_codificadas.append(notacion_fin[x])      
       self.metricas.append(posicion)
    self.metricas_menores_1=self.metricas[:2]     
  #primera iteracion  
  #segunda iteracion   
    if(longitud>2): 
      iteracion+=1
      bit_sec=secuencia[2:4]  
      valor=0
      m_acumulada=self.metricas[valor]
      for z in range(len(self.notaciones_codificadas)):
        for r in range(len(notacion_ini)):
          posicion=0  
          if(notacion_ini[r]==self.notaciones_codificadas[z]):                 
            if(str(bit_sec[0])!=str(salida1[r])):               
              posicion+=1  
              self.iteraciones.append(iteracion)
            if(str(bit_sec[1])!=str(salida2[r])):                
              posicion+=1 
              self.iteraciones.append(iteracion)
            self.notaciones_codificadas.append(notacion_fin[r])      
            self.metricas.append(posicion+m_acumulada) 
        valor+=1
        m_acumulada=self.metricas[valor]  
  #tercera iteracion  
    if(longitud>4): 
      iteracion+=1
      bit_sec=secuencia[4:6]  
      valor=0
      a_metricas=self.metricas[2:6]
      m_acumulada=a_metricas[valor]
      not_codi_aux=self.notaciones_codificadas[2:6]
      for z in range(len(not_codi_aux)):
        for r in range(len(notacion_ini)):
          posicion=0  
          if((notacion_ini[r]==not_codi_aux[z])): 
            if(str(bit_sec[0])!=str(salida1[r])):               
              posicion+=1  
              self.iteraciones.append(iteracion)
            if(str(bit_sec[1])!=str(salida2[r])):                
              posicion+=1 
              self.iteraciones.append(iteracion)
            self.notaciones_codificadas.append(notacion_fin[r])      
            self.metricas.append(posicion+m_acumulada)          
        valor+=1
        if(valor<4):
          m_acumulada=a_metricas[valor]
  #cuarta, quinta y sexta iteracion 
    metricas_menores_2=a_metricas 
    if(longitud>6 and longitud<13):
      temp_metrica=self.metricas[-8:]
      temp_estados=self.notaciones_codificadas[-8:]
      metricas_menores_3=self.obtener_menores_metricas(temp_metrica,temp_estados,self.estados_prg)
      menores_metricas=metricas_menores_3  
      nva_secuencia=secuencia[6:8]  
      a_metricas=self.proceso_iteracion(longitud,iteracion,nva_secuencia,menores_metricas)
      temp_metrica=self.metricas[-8:]
      temp_estados=self.notaciones_codificadas[-8:]
      metricas_menores_4=self.obtener_menores_metricas(temp_metrica,temp_estados,self.estados_prg)
      menores_metricas=metricas_menores_4 
      nva_secuencia=secuencia[8:10]  
      iteracion+=1
      a_metricas=self.proceso_iteracion(longitud,iteracion,nva_secuencia,menores_metricas)   
      temp_metrica=self.metricas[-8:]
      temp_estados=self.notaciones_codificadas[-8:]
      metricas_menores_5=self.obtener_menores_metricas(temp_metrica,temp_estados,self.estados_prg)
      menores_metricas=metricas_menores_5
      nva_secuencia=secuencia[10:12] 
      iteracion+=1
      self.a_metricas=self.proceso_iteracion(longitud,iteracion,nva_secuencia,menores_metricas)  
    tabla = pd.DataFrame()
    tabla['Iteración'] = self.iteraciones
    tabla['Metrica'] = self.metricas
    tabla['Estado Sgte'] = self.notaciones_codificadas   
    print(tabulate(tabla, headers='keys', tablefmt='fancy_grid')) 
    temp_metrica=self.metricas[-8:]
    temp_estados=self.notaciones_codificadas[-8:]
    metricas_menores_6=self.obtener_menores_metricas(temp_metrica,temp_estados,self.estados_prg)
    print("\n Metricas menores obtenidas por iteración")
    print("\tPrimera iteracion:",self.metricas_menores_1)  
    print("\tSegunda iteracion:",metricas_menores_2)   
    print("\tTercera iteracion:",metricas_menores_3)  
    print("\tCuarta iteracion :",metricas_menores_4)    
    print("\tQuinta iteracion :",metricas_menores_5)  
    print("\tSexta iteracion  :",metricas_menores_6)
    self.metricas_menores_iteracion(metricas_menores_6,temp_metrica,temp_estados)
  
#======función para obtener las metricas menores por iteracion==========
  def obtener_menores_metricas(self, temp_metrica,temp_estados,estados_prg):
    menor=0
    bandera=0
    menores_metricas=[]
    for h in range(len(estados_prg)):
      for e in range(len(temp_estados)):
         if estados_prg[h]==temp_estados[e]:       
           if bandera==0:
              menor=temp_metrica[e] 
              bandera=1
           if menor>temp_metrica[e]:
             menor=temp_metrica[e] 
      menores_metricas.append(menor)
      menor=0 
      bandera=0
    return menores_metricas

#======función para obtener las menores metricas por iteracion==========
  def metricas_menores_iteracion(self, metricas_menores_6,temp_metrica,temp_estados):
    menor=10
    for q in range(len(metricas_menores_6)):     
       if menor>metricas_menores_6[q]:
           menor=metricas_menores_6[q]         
    temp=menor 
    print("\nTrayectoria de solución por iteración")
    for aux in range(6,0,-1):  
      for valor_iteracion in range(len(self.iteraciones)):       
         if(str(aux)==str(self.iteraciones[valor_iteracion])):       
           if menor>=self.metricas[valor_iteracion]:
                menor=self.metricas[valor_iteracion] 
                print("\t",aux,":",self.metricas[valor_iteracion],
                    self.notaciones_codificadas[valor_iteracion])    
      menor=temp

#======función para obtener las metricas por iteracion==========
  def proceso_iteracion(self,longitud,iteracion,nva_secuencia,menores_metricas):
    iteracion+=1
    bit_sec=nva_secuencia 
    valor=0
    a_metricas=menores_metricas
    m_acumulada=a_metricas[valor]
    not_codi_aux=self.estados_prg
    for z in range(len(not_codi_aux)):
      for r in range(len(self.notacion_ini)):
        posicion=0  
        if((self.notacion_ini[r]==not_codi_aux[z])): 
          if(str(bit_sec[0])!=str(self.salida1[r]) ):               
            posicion+=1  
            self.iteraciones.append(iteracion)
          if(str(bit_sec[1])!=str(self.salida2[r])):                
            posicion+=1 
            self.iteraciones.append(iteracion)
          self.notaciones_codificadas.append(self.notacion_fin[r])      
          self.metricas.append(posicion+m_acumulada)          
      valor+=1
      if(valor<4):
        m_acumulada=a_metricas[valor]
    return a_metricas
#===================================================================
objeto=Principal()  
if __name__ == '__main__':
  objeto.principal()  