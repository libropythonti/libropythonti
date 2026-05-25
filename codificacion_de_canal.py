import numpy as np
from operator import xor
from tabulate import tabulate
import pandas as pd
import random
class Principal():
  m_paridad=[]
  m_codificada=[]
  m_generadora_g=[]
  v_m_paridad=[] 
  v_m_codificada=[]
  v_palabra_codificada=[]
  v_p_codificada_ph=[]
  v_m_codificada_ph=[]
  binarios=[]
  t_v_palabra_codificada=[]
  cta_unos=[]
  palabra_error=[]
  error=['Sin error','Primer bit','Segundo bit','Tercer bit', 'Cuarto bit',
       'Quinto bit','Sexto bit','Septimo bit']
  verifica=0
  verdad=True
#========Función longitud palabras_ mensaje==============================     
  def principal(self):
    p_codificada = int( (input ('Dígite longitud de las palabras codificadas (n):')))
    l_mensaje = int( (input ('Dígite longitud del mensaje (k):')))
    print("\n========================================================")
    print("Matriz de verificacion de paridad") 
    for x in range(l_mensaje):
       for y in range(l_mensaje-1):
         valor=eval(input("Valor matriz paridad"+str([x,y])+":"))
         self.v_m_paridad.append(valor)
    matriz = np.array(self.v_m_paridad)
    m_paridad= matriz.reshape(l_mensaje,l_mensaje-1)
    print("\n========================================================")        
    print ("Matriz de coeficientes (P) de tamaño k filas * n-k columnas") 
    print(tabulate(m_paridad, tablefmt='fancy_grid'))
    m_generadora_g=self.matriz_g(l_mensaje,m_paridad)
    verificador=self.verificar_xor(l_mensaje,m_paridad)  
    if(verificador==0):
      self.verdad=True 
      while(self.verdad):
        m_codificada=self.mensaje(l_mensaje,p_codificada,m_generadora_g)
        v_palabra_codificada=self.hallar_palabra_codificada(p_codificada, l_mensaje,m_codificada)
        self.verificar_palabra_codificada(p_codificada,l_mensaje, m_paridad,v_palabra_codificada)
        continuar=((input ('Desea verificar otro mensaje (S/N):'))).upper()
        if(continuar!='S'):
         self.verdad=False  
    else:
      print("No se cumple el XOR")  
    if(self.verdad!=True):
      self.conjunto_palabras_codigo(l_mensaje,p_codificada,m_generadora_g,m_paridad)   
      
#=============Función matriz generadora G==================================     
  def matriz_g(self,l_mensaje,m_paridad):  
    print("\n========================================================")
    matriz_identidad=np.identity(l_mensaje) 
    print("Matriz identidad de k filas * k columnas")
    print(tabulate(matriz_identidad, tablefmt='fancy_grid'))
    m_generadora_g=np.concatenate(((m_paridad),(matriz_identidad)), axis=1)   
    print("\n========================================================")
    print("Matriz generadora (G)") 
    print(tabulate(m_generadora_g, tablefmt='fancy_grid'))
    print("\n========================================================")
    return m_generadora_g

#==========Función para verificarr XOR==================================     
  def verificar_xor(self,l_mensaje,m_paridad):     
    for x in range(l_mensaje-1): 
      bandera=0
      for y in range(1,l_mensaje,1):        
        if(bandera==0):  
          valor=xor(bool(m_paridad[0,x]),bool(m_paridad[y,x]))                      
          bandera=1
        else:
          valor=xor(bool(valor),bool(m_paridad[y,x]))                    
      if valor!=1:       
        verificador=1
        return verificador
      else:
        verificador=0
    return verificador   
       
#=========Función para solicitar mensaje==================================     
  def mensaje(self,l_mensaje,p_codificada,m_generadora_g):
    v_m_codificada=[] 
    verdad=True 
    while(verdad==True):  
      mensaje=(input ('Dígite mensaje de longitud K para verificar paridad:'))
      mensaje=list(map(int, mensaje))
      if (len(mensaje)>4 or len(mensaje)<4):
        print("Longitud del mensaje no puede ser mayor o menor que k")      
      else:       
        verifica=self.validar_binario(mensaje)
        if verifica==0:
          verdad=False   
        else:    
          verdad=True
    print("\n========================================================")
    print("Matriz resultante del producto mensaje * matriz G")
    for x in range(len(mensaje)):
      for y in range(p_codificada):
        valor=mensaje[x]*m_generadora_g[x,y]  
        v_m_codificada.append(valor)
    matriz = np.array(v_m_codificada)
    m_codificada= matriz.reshape(l_mensaje,p_codificada) 
    print(tabulate(m_codificada, tablefmt='fancy_grid')) 
    return m_codificada  
 
#=========Función para verificar numero binario===========================
  def validar_binario(self, mensaje):    
    verifica=0 
    for x in range(len(mensaje)):
      if(int(mensaje[x])!=0):
        if(int(mensaje[x])!=1):           
          verifica=verifica+1  
    if(verifica!=0):
      print("Solo se deben digitar 1 o 0")      
    return verifica 

#========Función para hallar la palabra codificada=========================    
  def hallar_palabra_codificada(self,p_codificada,l_mensaje,m_codificada):
    v_palabra_codificada=[]
    for x in range(p_codificada): 
      bandera=0
      for y in range(1,l_mensaje,1):  
        if(bandera==0):  
          valor=xor(bool(m_codificada[0,x]),bool(m_codificada[y,x]))
          bandera=1
        else:
          valor=xor(bool(valor),bool(m_codificada[y,x]))          
      if valor==True:
        v_palabra_codificada.append(1)
      else:  
        v_palabra_codificada.append(0)      
    print("\n========================================================")     
    print("Valores de la palabra codificada: ",v_palabra_codificada)
    return v_palabra_codificada

#========Función para verificar si la palabra codificada es correcta======      
  def verificar_palabra_codificada(self,p_codificada,l_mensaje, m_paridad,v_palabra_codificada):  
    matriz_identidad_h=np.identity(l_mensaje-1) 
    print("\n========================================================")
    print("Matriz identidad de n-k filas * n-k columnas")
    print(tabulate(matriz_identidad_h, tablefmt='fancy_grid'))
    matriz=np.array(m_paridad)
    transpuesta_m_paridad=matriz.transpose()
    print("\n========================================================")
    print("Transpuesta de la matriz de coeficientes (P)")
    print(tabulate(transpuesta_m_paridad, tablefmt='fancy_grid'))
    matriz_generadora_h=np.concatenate(((matriz_identidad_h),(transpuesta_m_paridad)), axis=1)   
    print("\n========================================================")
    print("Matriz de verificacion de paridad (H)") 
    print(tabulate(matriz_generadora_h, tablefmt='fancy_grid'))
    matriz=np.array(matriz_generadora_h)
    transpuesta_matriz_generadora_ph=matriz.transpose()
    print("\n========================================================")
    print("Transpuesta de verificacion de paridad (H)")
    print(tabulate(transpuesta_matriz_generadora_ph, tablefmt='fancy_grid'))
    print("\n========================================================")
    print("Matriz resultante de la multiplicacion de la palabra codificada")
    print("Con la matriz transpuesta de H")
    v_m_codificada_ph=[]
    v_p_codificada_ph=[]
    for x in range(len(v_palabra_codificada)):
      for y in range(l_mensaje-1):
        valor=v_palabra_codificada[x]*transpuesta_matriz_generadora_ph[x,y]  
        v_m_codificada_ph.append(valor)
    matriz = np.array(v_m_codificada_ph)
    matriz_codificada_ph= matriz.reshape(p_codificada,l_mensaje-1) 
    print(tabulate(matriz_codificada_ph, tablefmt='fancy_grid'))  
    for x in range(l_mensaje-1): 
      bandera=0
      for y in range(1,p_codificada,1):  
        if(bandera==0):  
          valor=xor(bool(matriz_codificada_ph[0,x]),bool(matriz_codificada_ph[y,x]))
          bandera=1
        else:
          valor=xor(bool(valor),bool(matriz_codificada_ph[y,x]))          
      if valor==True:
        v_p_codificada_ph.append(1)
      else:  
        v_p_codificada_ph.append(0)      
    print("\n========================================================")    
    print("Verificacion de la paridad de la palabra codificada: ",v_p_codificada_ph)
    print("\n========================================================") 
    return v_p_codificada_ph

#=======Función para generar binarios==================================     
  def numeros_binarios(self,l_mensaje):
    for decimal in range(l_mensaje*l_mensaje):
      binario=format(decimal,"b")
      if(len(binario)<2):
        binario="000"+binario
      if(len(binario)<3):
        binario="00"+binario
      if(len(binario)<4):
        binario="0"+binario         
      self.binarios.append(binario) 
 
#==========Función ensaje binario==================================  
  def mensaje_binarios(self,l_mensaje,p_codificada,m_generadora_g):
    v_m_codificada=[]
    m_codificada=[]
    print("\n========================================================") 
    for b in range(len(self.binarios)):
      mensaje=self.binarios[b]  
      for x in range(len(mensaje)):
        for y in range(p_codificada):
          valor=int(mensaje[x])*m_generadora_g[x,y]  
          v_m_codificada.append(valor)
      matriz = np.array(v_m_codificada)
      m_codificada= matriz.reshape(l_mensaje,p_codificada)    
      self.valores_palabra_codificada(p_codificada, l_mensaje,m_codificada)
      m_codificada=[]
      v_m_codificada=[]  
  
#=====Función valores de la palabra codificada===========================    
  def valores_palabra_codificada(self,p_codificada,l_mensaje,m_codificada):
    v_palabra_codificada=[]
    for x in range(p_codificada): 
      bandera=0
      for y in range(1,l_mensaje,1):  
        if(bandera==0):  
          valor=xor(bool(m_codificada[0,x]),bool(m_codificada[y,x]))
          bandera=1
        else:
          valor=xor(bool(valor),bool(m_codificada[y,x]))          
      if valor==True:
        v_palabra_codificada.append(1)
      else:  
        v_palabra_codificada.append(0)      
    self.t_v_palabra_codificada.append(v_palabra_codificada)
 
#=========Función conjunto resultante palabra codigo===================  
  def conjunto_palabras_codigo(self, l_mensaje,p_codificada,m_generadora_g,m_paridad):
    self.numeros_binarios(l_mensaje)
    self.mensaje_binarios(l_mensaje,p_codificada,m_generadora_g)
    cuenta=0  
    for x in range(len(self.t_v_palabra_codificada)):
      mensaje_b=self.t_v_palabra_codificada[x]
      for y in range(len(mensaje_b)):
        if(int(mensaje_b[y])==1):
          cuenta=cuenta+1 
      self.cta_unos.append(cuenta) 
      cuenta=0           
    print("Generación conjunto resultante de palabras código")
    tabla = pd.DataFrame()
    tabla['Mensaje'] = self.binarios
    tabla['Palabra código'] = self.t_v_palabra_codificada
    tabla['Peso de la Palabra'] = self.cta_unos
    print(tabulate(tabla, headers='keys', tablefmt='fancy_grid'))   
    self.capacidad_correcion_errores(self.cta_unos)
    self.calcular_sindrome(l_mensaje, p_codificada,m_paridad)
  
#=====Función Capacidad correccion de errores===================  
  def capacidad_correcion_errores(self,cta_unos):
    palabra_menor=0 
    ordenados=sorted(cta_unos)
    for x in range(len(ordenados)):
      if(cta_unos[x]>0): 
        palabra_menor=cta_unos[x]
        break
    print("========================================================")     
    print("Peso de la palabra menor distinta de cero:",palabra_menor)   
    print("Capacidad de corrección de errores:", (0.5*(palabra_menor-1)))
  
#===  Función capacidad correccion de errores===================  
  def calcular_sindrome(self,l_mensaje, p_codificada,m_paridad): 
    sindrome=[]   
    cambiar=1
    palabra_error=[]
    numero = random.randint(0, 15)
    v_p_codificada = self.t_v_palabra_codificada[numero]
    print("\n========================================================")   
    print ("Palabra código seleccionada para obtener sindromes:", v_p_codificada)
    v_p_codificada=list(map(int, v_p_codificada))   
    palabra_error.append(v_p_codificada)  
    sindrome.append([0, 0, 0])
    temporal=v_p_codificada[:] 
    if(temporal[0]==1):      
      temporal[0]=0
    else:
      temporal[0]=1  
    for z in range(len(temporal)):          
      matriz_identidad_h=np.identity(l_mensaje-1)  
      matriz=np.array(m_paridad)
      transpuesta_m_paridad=matriz.transpose()
      matriz_generadora_h=np.concatenate(((matriz_identidad_h),(transpuesta_m_paridad)), axis=1)   
      matriz=np.array(matriz_generadora_h)
      transpuesta_matriz_generadora_ph=matriz.transpose()
      v_m_codificada_ph=[]
      v_p_codificada_ph=[]
      for x in range(len(temporal)):
        for y in range(l_mensaje-1):
          valor=temporal[x]*transpuesta_matriz_generadora_ph[x,y]  
          v_m_codificada_ph.append(valor)
      matriz = np.array(v_m_codificada_ph)
      matriz_codificada_ph= matriz.reshape(p_codificada,l_mensaje-1) 
      for x in range(l_mensaje-1): 
        bandera=0
        for y in range(1,p_codificada,1):  
          if(bandera==0):  
            valor=xor(bool(matriz_codificada_ph[0,x]),bool(matriz_codificada_ph[y,x]))
            bandera=1
          else:
            valor=xor(bool(valor),bool(matriz_codificada_ph[y,x]))          
        if valor==True:
          v_p_codificada_ph.append(1)
        else:  
          v_p_codificada_ph.append(0)          
      palabra_error.append(temporal)            
      sindrome.append(v_p_codificada_ph)   
      if(cambiar<len(temporal)+1):      
        temporal=v_p_codificada[:]     
        if (cambiar>6):
          cambiar=6 
        if(temporal[cambiar]==1):
          temporal[cambiar]=0     
        else:
          temporal[cambiar]=1      
        cambiar=cambiar+1    
    print("\n========================================================")    
    print("Conjunto de síndromes para los errores de la palabra codificada")
    tabla = pd.DataFrame()
    tabla['Sindrome'] = sindrome
    tabla['Palabra codificada'] = palabra_error
    tabla['Posición del error'] = self.error
    print(tabulate(tabla, headers='keys', tablefmt='fancy_grid'))    
    
#================================
objeto=Principal()  
if __name__ == '__main__':
  objeto.principal()  
  
