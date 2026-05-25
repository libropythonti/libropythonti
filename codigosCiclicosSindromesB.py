import sympy
from sympy import degree
from sympy import expand
from sympy import sympify
from tabulate import tabulate
import pandas as pd
import random
class Principal():
  cod_polinomio_sin=[]
  dividendo_polinomio_sin=[]
  cociente_polinomio_sin=[]
  residuo_polinomio_sin=[]
  palabra_error=[]
  sindrome=[]
  error=['Sin error','Primer bit','Segundo bit','Tercer bit', 'Cuarto bit',
       'Quinto bit','Sexto bit','Septimo bit']
  superind = str.maketrans("23456789", "²³⁴⁵⁶⁷⁸⁹")
  terminos=['1','x ','x²','x³','x⁴','x⁵','x⁶']
  terminos_sindrome=['1','x ','x**2']
  x,y = sympy.symbols('x,y')
  palabra_codigo=['0000000','1010001','1110010','0100011','0110100','1100101',
                '1000110','0010111','1101000','0111001','0011010','1001011',
                '1011100','0001101','0101110','1111111']

#============función principal==================================
  def principal(self):  
    palabra_error=self.calcularSindrome()
    self.imprimirResultadosSindrome(palabra_error)

#============funciones operaciones polinomios========================
  def multiplicacion(self,p1, p2):
    return expand(p1 * p2)
  def suma(self, p1, p2):
    return expand(p1 + p2)

#=========función para eliminar coeficientes del residuo=============
  def eliminarCoeficientesResiduo(self,operacion,mensaje):    
    separar = str(operacion).split('+ ') 
    imprimir=""
    for i in range(len(separar)):
     if(separar[i]=='1'):
       imprimir+=separar[i]+"+"
     else:   
      if(ord(separar[i][0:1]) >= 48 and ord(separar[i][0:1]) <= 57):        
        if(int(separar[i][0:1])%2!=0):
         imprimir=imprimir+separar[i]
      else:     
         imprimir+=separar[i]+"+"   
    if (len(imprimir)==0):
      imprimir='0'+"+"      
    return imprimir[:-1]  

#===función para obtener el sindrome==========  
  def calcularSindrome(self):
    P3=1+self.x+self.x**3    
    palabra_error=[]
    numero = random.randint(0, 15)
    p_codigo_s = self.palabra_codigo[numero]  
    print("\n========================================================")   
    print ("Palabra código seleccionada para obtener sindromes:", p_codigo_s) 
    p_codigo_s=list(map(int, p_codigo_s))   
    palabra_error.append(p_codigo_s) 
    for z in range(7):
      temporal=p_codigo_s[:]    
      if(temporal[z]==0):       
        temporal[z]=1
      else:
        temporal[z]=0  
      palabra_error.append(temporal)
    for z in range(len(palabra_error)):
     mensaje=palabra_error[z]    
     imprimir=""
     exponente=0
     if(mensaje[0]==1):
       imprimir="1 + "      
     exponente=1 
     for v in range(1,len(mensaje),1):   
      if(mensaje[v]==0):
        exponente+=1 
      else: 
        if(exponente==1):
         imprimir+='x'+" + "   
         exponente+=1
        else: 
         imprimir+='x**'+str(exponente)+" + "
         exponente+=1
     self.dividendo_polinomio_sin.append(imprimir[:-2])     
     temporal=imprimir[:-2] 
     imprimircoc=""     
     P1=P3    
     if(len(temporal)==0 or str(temporal)=='1 '):
       self.residuo_polinomio_sin.append(temporal)
       self.cociente_polinomio_sin.append(' ') 
     else:
       P2=temporal               
       gradoA=sympy.Poly(P1)
       gradoB=sympy.Poly(P2)
       verdad=True             
       if(degree(gradoB)>=degree(gradoA)):                                                         
         diferencia=degree(gradoB)-degree(gradoA)     
         imprimircoc=""            
         while(verdad==True):                    
          P1=P3 
          P2=self.x**diferencia     
          imprimircoc+=str(P2)+"+"        
          producto=self.multiplicacion(P1, P2)                      
          P1=sympify(temporal)      
          P2=sympify(producto) 
          sumaresiduo=self.suma(P1,P2)        
          sumaresiduoF=self.eliminarCoeficientesResiduo(sumaresiduo,mensaje) 
          if(sumaresiduoF=='0' or sumaresiduoF=='1'):
             self.residuo_polinomio_sin.append(sumaresiduoF)
             self.cociente_polinomio_sin.append(imprimircoc[:-1])               
             verdad=False   
             break 
          else:
            gradoB=sympy.Poly(sumaresiduoF)
          if(degree(gradoB)>=degree(gradoA)): 
             diferencia=degree(gradoB)-degree(gradoA) 
             temporal=sumaresiduoF            
          else:
             if (sumaresiduoF=='x' or sumaresiduoF=='x**2 +x' ): 
               self.residuo_polinomio_sin.append(sumaresiduoF+" ")
             else:
              self.residuo_polinomio_sin.append(sumaresiduoF)   
             self.cociente_polinomio_sin.append(imprimircoc[:-1])               
             verdad=False   
             break
       else:
         self.residuo_polinomio_sin.append(temporal)
         self.cociente_polinomio_sin.append(imprimircoc[:-1])                   
    return palabra_error

#===función para imprimir resultados========== 
  def imprimirResultadosSindrome(self, palabra_error):
    for z in range(7):
      res_sindrome=""  
      sindrome=[]
      for i in range(8): 
        for z in range(3): 
         if (self.terminos_sindrome[z] in str(self.residuo_polinomio_sin[i]) ):                            
           res_sindrome+="1"
         else:          
           res_sindrome+="0"
        sindrome.append(res_sindrome)            
        res_sindrome=""
    for i in range(8):           
      superindice=str(self.dividendo_polinomio_sin[i].translate(self.superind))    
      nuevo= superindice.replace('*', '')
      self.dividendo_polinomio_sin[i]=nuevo 
      superindice=str(self.cociente_polinomio_sin[i].translate(self.superind))    
      nuevo= superindice.replace('*', '')
      self.cociente_polinomio_sin[i]=nuevo 
      if ('x**2' in str(self.residuo_polinomio_sin[i]) ): 
        superindice=str(self.residuo_polinomio_sin[i].translate(self.superind))    
        nuevo= superindice.replace('*', '')
        self.residuo_polinomio_sin[i]=nuevo     
    tabla = pd.DataFrame()
    tabla['Palabra código'] = self.palabra_error  
    tabla['Dividendo'] = self.dividendo_polinomio_sin
    tabla['Residuo'] = self.residuo_polinomio_sin
    tabla['Cociente'] = self.cociente_polinomio_sin 
    tabla['Sindrome'] = sindrome 
    tabla['Error'] = self.error   
    print(tabulate(tabla, headers='keys', tablefmt='fancy_grid')) 
   
#=================================================   
objeto=Principal()  
if __name__ == '__main__':
  objeto.principal()


  