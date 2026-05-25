import math
class Principal():
 def principal(self):    
  verdad=True
  while(verdad):
    m = input("Digite parametro m (>=3): ")
    if(int(m)<3):
      print("m debe ser mayor o igual que 3") 
      verdad=True
    else:
      verdad=False 
  t=(math.pow(2,int(m))-1)/2
  print("El valor del parametro t es:",t)
  print("se realizaran las operaciones para t menor que:",math.trunc(t))
  for i in range(1,math.trunc(t),1):
    print("\nPara t igual a:",i)  
    n=math.pow(2,int(m))-1  
    print("\tLongitud del bloque (n=2^m-1):",math.trunc(n))
    k=n-(int(m)*i)
    print("\tNúmero de bits del mensaje (k≥n-mt):",math.trunc(k))
    d_min=(2*i)+1
    print("\tDistancia mínima (d_min≥2t+1):",math.trunc(d_min))
    print("\tEl código BCH es (",math.trunc(n),",",math.trunc(k),",",i,")")
 
#=================================================   
objeto=Principal()  
if __name__ == '__main__':
  objeto.principal()


