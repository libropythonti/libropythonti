import sympy
from sympy import degree
from tabulate import tabulate
import pandas as pd
class Principal():
  binarios=[]
  cod_polinomio=[]
  dividendo_polinomio=[]
  cociente_polinomio=[]
  residuo_polinomio=[]
  palabra_codificada=[]
  palabra_codigo=[]
  peso_palabra=[]
  subindice = str.maketrans("23456789", "²³⁴⁵⁶⁷⁸⁹")
  terminos=['1','x ','x²','x³','x⁴','x⁵','x⁶']
  x,y = sympy.symbols('x,y')

#============función principal==================================
  def principal(self):
    P1 = input("Primer Polinomio: ")
    P2 = input("Segundo Polinomio: ")
    P3 = input("Tercer Polinomio: ")  
    Poly1 = sympy.Poly(P1)
    Poly2 = sympy.Poly(P2)
    Poly3 = sympy.Poly(P3)
    operacion=self.multiplicacionTriple(Poly1, Poly2, Poly3)
    imprimir=self.eliminarCoeficientes(operacion, "Producto de los tres polinomios")
    superindice=imprimir.translate(self.subindice)
    nuevo= superindice.replace('*', '')
    print("\nEl polinomio original es:",nuevo)   
    superindice=P3.translate(self.subindice)
    nuevo= superindice.replace('*', '')
    print("El polimonio generador g(x) es:",nuevo)
    h_x=self.multiplicacionDoble(Poly1, Poly2)  
    imprimir=self.eliminarCoeficientes(h_x, "Producto de los polinomios(P1,P2):") 
    self.superindice=imprimir.translate(self.subindice)
    nuevo= superindice.replace('*', '')
    print("El polimonio de verificacion de paridad h(x) es:", nuevo)
    print("\n=========================================================")
    self.polinomios(P3)
    self.imprimirResultados()
  
#=========funciones para cada operacion========================
  def multiplicacionTriple(self,p1, p2, p3):
    return p1 * p2 * p3
  def multiplicacionDoble(self,p1, p2):
    return p1 * p2
  def suma(self,p1, p2):
    return p1 + p2
  def resta(self,p1, p2):
    return p1 - p2
  def division(self,p1, p2):
    return p1 / p2

#=========función para obtener numeros binarios=======================
  def numeros_binarios(self):
    for decimal in range(16):
       binario=format(decimal,"b")
       if(len(binario)<2):
          binario="000"+binario
       if(len(binario)<3):
          binario="00"+binario
       if(len(binario)<4):
          binario="0"+binario         
       self.binarios.append(binario)
     
#=========función para eliminar coeficientes=======================
  def eliminarCoeficientes(self,operacion, texto):
    separar = str(operacion).split('+ ')
    quitar=separar[0].replace('Poly(',' ')
    separar[0]=quitar
    separar[len(separar)-1]='1'
    print("\n",texto) 
    print(separar)
    imprimir=""
    for i in range(len(separar)):
      if(ord(separar[i][0:1]) >= 48 and ord(separar[i][0:1]) <= 57):
        if(int(separar[i][0:1])%2!=0):
          imprimir=imprimir+separar[i]
      else:
        imprimir+=separar[i]+"+ "
    return imprimir      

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

#===función para obtener dividendo, residuo y cociente==========
  def polinomios(self,P3):
     self.numeros_binarios()
     for z in range(len(self.binarios)):
       mensaje=self.binarios[z]
       if(mensaje=='0000'):
         self.cociente_polinomio.append(' ')  
       imprimir=""
       exponente=1
       if(mensaje[0]=='1'):
         imprimir="1+"  
       exponente=1 
       for v in range(1,len(mensaje),1):   
        if(mensaje[v]=='0'):
          exponente+=1 
        else:  
          if(exponente==1):  
            imprimir+='x'+"+"
            exponente+=1
          else:
            imprimir+='x**'+str(exponente)+"+"
            exponente+=1
       self.cod_polinomio.append(imprimir[:-1])            
       if(len(imprimir[:-1])>0):       
         P1='x**3' # esto es Xn-k
         P2=imprimir[:-1]    
         if(P2=='1'):       
            self.dividendo_polinomio.append(P1)           
            dividendoF=P1
         else:
            Poly1 = sympy.Poly(P1)
            Poly2 = sympy.Poly(P2)
            dividendo=self.multiplicacionDoble(Poly1, Poly2) 
            dividendoT=str(dividendo).replace('Poly(','')
            dividendoF=dividendoT.replace(", x, domain='ZZ')",'')  
            self.dividendo_polinomio.append(dividendoF)           
         P1=P3
         P2=dividendoF                   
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
            if(P2==1):              
             residuoF=P3
            else:
             Poly1 = sympy.Poly(P1)
             Poly2 = sympy.Poly(P2)
             residuo=self.multiplicacionDoble(Poly1, Poly2)            
             residuoT=str(residuo).replace('Poly(','')
             residuoF=residuoT.replace(", x, domain='ZZ')",'') 
            P1=residuoF 
            P2=dividendoF              
            Poly1 = sympy.Poly(P1)
            Poly2 = sympy.Poly(P2)
            sumaresiduo=self.suma(Poly1,Poly2)                  
            sumaresiduoT=str(sumaresiduo).replace('Poly(','')          
            sumaresiduoF=sumaresiduoT.replace(", x, domain='ZZ')",' ')   
            sumaresiduoF=self.eliminarCoeficientesResiduo(sumaresiduoF,mensaje)           
            if sumaresiduoF=='0' or sumaresiduoF=='1':
               gradoB=sympy.Poly(self.x)  
            else:    
               gradoB=sympy.Poly(sumaresiduoF)
            if(degree(gradoB)>=degree(gradoA)): 
               diferencia=degree(gradoB)-degree(gradoA) # 1                     
               dividendoF=sumaresiduoF 
            else:
              self.residuo_polinomio.append(sumaresiduoF)
              self.cociente_polinomio.append(imprimircoc[:-1])               
              verdad=False    
       else:
         self.dividendo_polinomio.append(' ')      
         self.residuo_polinomio.append('')      
  
#===función para imprimir resutados==========
  def imprimirResultados(self):     
    for i in range(16):           
      superindice=self.cod_polinomio[i].translate(self.subindice)
      nuevo= superindice.replace('*', '')
      self.cod_polinomio[i]=nuevo   
      superindice=self.dividendo_polinomio[i].translate(self.subindice)
      nuevo= superindice.replace('*', '')    
      self.dividendo_polinomio[i]=nuevo
      superindice=self.residuo_polinomio[i].translate(self.subindice)
      nuevo= superindice.replace('*', '')
      self.residuo_polinomio[i]=nuevo  
      superindice=self.cociente_polinomio[i].translate(self.subindice)
      nuevo= superindice.replace('*', '')
      self.cociente_polinomio[i]=nuevo
    for i in range(16): 
        if(len(self.residuo_polinomio[i])>0 and len(self.dividendo_polinomio[i])>0):
          temporal=self.dividendo_polinomio[i]+"+"+self.residuo_polinomio[i]  
        else:  
          temporal=''
        self.palabra_codificada.append(temporal)
    for z in range(16):
      palabra_cod=""  
      for i in range(7):        
        if (self.terminos[i] in self.palabra_codificada[z] ):                         
          palabra_cod+="1"
        else:
          palabra_cod+="0"
      self.palabra_codigo.append(palabra_cod)  
    cuenta=0    
    for z in range(len(self.palabra_codigo)):
       palabra=self.palabra_codigo[z]
       for n in range(len(palabra)):
         if(int(palabra[n])==1):
           cuenta=cuenta+1 
       self.peso_palabra.append(cuenta) 
       cuenta=0 
    tabla = pd.DataFrame()
    tabla['Mensaje'] = self.binarios
    tabla['Polinomio'] = self.cod_polinomio
    tabla['Dividendo'] = self.dividendo_polinomio
    tabla['Residuo'] = self.residuo_polinomio
    tabla['Cociente'] = self.cociente_polinomio    
    tabla['Palabra codificada'] = self.palabra_codificada
    tabla['Palabra codigo'] = self.palabra_codigo
    tabla['Peso'] = self.peso_palabra
    print(tabulate(tabla, headers='keys', tablefmt='fancy_grid')) 
  
#=================================================   
objeto=Principal()  
if __name__ == '__main__':
  objeto.principal()


  