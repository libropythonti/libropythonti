import sympy
from sympy import degree
from sympy import expand
from sympy import sympify
from tabulate import tabulate
import pandas as pd
class Principal():
  dividendo_polinomio=[]
  cociente_polinomio=[]
  residuo_polinomio=[]
  dividendo_polinomio_sin=[]
  cociente_polinomio_sin=[]
  residuo_polinomio_sin=[]
  palabra_codigo=[]
  sindrome=[]
  error=['Sin error','Quinceavo bit','Catorceavo bit','Treceavo bit'
       ,'Doceavo bit','Onceavo bit','Decimo bit','Noveno bit','Octavo bit'
       ,'Septimo bit','Sexto bit','Quinto bit','Cuarto bit','Tercer bit'
       ,'Segundo bit','Primer bit']
  superind = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
  polinomio=['x**14','x**13','x**12','x**11','x**10','x**9','x**8','x**7',
           'x**6','x**5','x**4','x**3','x**2','x ','1']
  terminos_sindrome=['x**3','x**2 ','x ', '1']
  x,y = sympy.symbols('x,y')

#============función principal==================================
  def principal(self):
    verdad=True
    k=11
    while(verdad):
      mensaje = input("Digite mensaje:")    
      if(int(len(mensaje))<k or int(len(mensaje))>k):
        print("El mensaje debe contener ", k, " bits") 
        verdad=True
      else:
        verifica=self.validar_binario(mensaje) 
        if(verifica==0):
          verdad=False   
        else:
          verdad=True
    coeficientes=self.operacionesPolinomio(mensaje)  
    palabra_error=self.calcularSindrome(coeficientes)  
    self.imprimirResultadosSindrome(palabra_error)

#============función para validar numero binario=================
  def validar_binario(self,mensaje):    
    verifica=0 
    for x in range(len(mensaje)):
      if(int(mensaje[x])!=0):
        if(int(mensaje[x])!=1):           
          verifica=verifica+1  
    if(verifica!=0):
      print("Solo se deben digitar 1 o 0")      
    return verifica 

#============funciones operaciones polinomios========================
  def multiplicacion(self,p1, p2):
    return expand(p1 * p2)
  def suma(self,p1, p2):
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

#===función para obtener el polinomio del mensaje==================  
  def operacionesPolinomio(self,mensaje):  
    P3=self.x**4+self.x+1   
    palabra_codigo=[]  
    print("\n========================================================")   
    print ("Palabra código (mensaje) digitado:", mensaje) 
    p_codigo=list(map(int, mensaje))   
    palabra_codigo.append(p_codigo)  
    for z in range(len(palabra_codigo)):
     mensaje=palabra_codigo[z]    
     imprimir=""
     exponente=10         
     for v in range(len(mensaje)):      
      if(mensaje[v]==0):
        exponente-=1 
        if(exponente==-1):
          imprimir=imprimir[:-2]
          break
      else: 
        if(exponente>1):
         imprimir+='x**'+str(exponente)+" + "
         exponente-=1     
        if(exponente==1 and mensaje[v+1]==1):
         imprimir+="x"+" + "   
         exponente-=1
        if(exponente==0):          
          if(mensaje[10]==1):  
            imprimir+=" 1"  
            break
          else:
            imprimir=imprimir[:-2]
            break          
     imprimirf=self.multiplicacion(sympify(self.x**4), sympify(imprimir))     
     self.dividendo_polinomio.append(str(imprimirf))     
     temporal=str(imprimirf)
     imprimircoc=""     
     P1=P3    
     if(len(temporal)==0 or str(temporal)=='1 '):
       self.residuo_polinomio.append(temporal)
       self.cociente_polinomio.append(' ') 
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
             self.residuo_polinomio.append(sumaresiduoF)
             self.cociente_polinomio.append(imprimircoc[:-1])               
             verdad=False   
             break 
          else:
            gradoB=sympy.Poly(sumaresiduoF)
          if(degree(gradoB)>=degree(gradoA)): 
             diferencia=degree(gradoB)-degree(gradoA) 
             temporal=sumaresiduoF            
          else:
             if (sumaresiduoF=='x' or sumaresiduoF=='x**2 +x' ): 
               self.residuo_polinomio.append(sumaresiduoF+" ")
             else:
              self.residuo_polinomio.append(sumaresiduoF)   
             self.cociente_polinomio.append(imprimircoc[:-1])               
             verdad=False   
             break
       else:
         self.residuo_polinomio.append(temporal)
         self.cociente_polinomio.append(imprimircoc[:-1])
    dividendo="".join(self.dividendo_polinomio)
    residuo="".join(self.residuo_polinomio)  
    if(residuo=='0'):
      coeficientes=self.convertir_A_Palabra_Codigo(dividendo)  
    else:
      coeficientes=self.convertir_A_Palabra_Codigo(dividendo+" + "+residuo)    
    return coeficientes

#=======función para convertir polinomio a palabra codigo  ===========
  def convertir_A_Palabra_Codigo(self,polinomio_actual): 
    coeficientes_poli=""  
    for i in range(len(self.polinomio)):    
     if (self.polinomio[i] in str(polinomio_actual)):    
       if(polinomio_actual[-1]!='1' and i==14):
         coeficientes_poli+='0'
       else:
         coeficientes_poli+='1'   
     else:
       coeficientes_poli+='0'    
    return coeficientes_poli  
     
#=======función para calcular sindrome================================
  def calcularSindrome(self,mensaje):  
    P3=self.x**4+self.x+1   
    palabra_error=[]
    print("\n========================================================")
    print ("Palabra código obtenida para generar sindromes:", mensaje) 
    p_codigo_s=list(map(int, mensaje))   
    palabra_error.append(p_codigo_s) 
    for z in range(15):
      temporal=p_codigo_s[:]    
      if(temporal[z]==0):       
        temporal[z]=1
      else:
        temporal[z]=0  
      palabra_error.append(temporal)
    for z in range(len(palabra_error)):     
     mensaje=palabra_error[z]    
     imprimir=""
     exponente=14 
     for v in range(len(mensaje)):       
      if(mensaje[v]==0):
        exponente-=1
        if(exponente==-1):
          imprimir=imprimir[:-2]
          break
      else: 
        if(exponente>1):
         imprimir+='x**'+str(exponente)+" + "
         exponente-=1     
        if(exponente==1):
         imprimir+="x "+" + "   
         exponente-=1
        if(exponente==0):          
          if(mensaje[14]==1):  
            imprimir+="1"  
            break
          else:
            imprimir=imprimir[:-2]          
            break
     self.dividendo_polinomio_sin.append(str(imprimir))  
     temporal=str(imprimir)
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
              self.residuo_polinomio_sin.append(sumaresiduoF+" ")   
             self.cociente_polinomio_sin.append(imprimircoc[:-1])               
             verdad=False   
             break
       else:
         self.residuo_polinomio_sin.append(temporal)
         self.cociente_polinomio_sin.append(imprimircoc[:-1])      
    return palabra_error

#===función para imprimir resultados========== 
  def imprimirResultadosSindrome(self,palabra_error): 
    for z in range(7):
      res_sindrome=""  
      sindrome=[]
      for i in range(16): 
        for z in range(4):           
         if (self.terminos_sindrome[z] in str(self.residuo_polinomio_sin[i]) ):                            
           res_sindrome+="1"
         else:          
           res_sindrome+="0"
        sindrome.append(res_sindrome)            
        res_sindrome=""
    for i in range(16):           
      superindice=str(self.dividendo_polinomio_sin[i].translate(self.superind))    
      nuevo= superindice.replace('*', '')
      self.dividendo_polinomio_sin[i]=nuevo 
      if(self.dividendo_polinomio_sin[i][-1]=='¹'):
        self.dividendo_polinomio_sin[i]=self.dividendo_polinomio_sin[i][:-1]+"1"  
      superindice=str(self.cociente_polinomio_sin[i].translate(self.superind))    
      nuevo= superindice.replace('*', '')
      self.cociente_polinomio_sin[i]=nuevo 
      if(self.cociente_polinomio_sin[i][-1]=='¹'):
        self.cociente_polinomio_sin[i]=self.cociente_polinomio_sin[i][:-1]+"1"          
      if ('x**2' in str(self.residuo_polinomio_sin[i]) or 'x**3' in str(self.residuo_polinomio_sin[i]) ): 
        superindice=str(self.residuo_polinomio_sin[i].translate(self.superind))    
        nuevo= superindice.replace('*', '')
        self.residuo_polinomio_sin[i]=nuevo       
        nuevo=self.residuo_polinomio_sin[i].replace('¹', '1')
        self.residuo_polinomio_sin[i]=nuevo  
    tabla = pd.DataFrame()
    tabla['Palabra código'] = palabra_error  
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



  