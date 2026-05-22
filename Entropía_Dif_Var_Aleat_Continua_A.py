import sympy as sp
from scipy import integrate
from math import log

verdad=True
def f(x):
    return (1/x)*log((1/(1/x)),10)

while(verdad):
  inferior=float(input("Digite limite inferior:"))
  superior=float(input("Digite limite superior:"))
  if(inferior>=superior):
    print ("\nEl limite inferior debe ser menor que el superior")
    verdad=True
  else:
    verdad=False  
x = sp.Symbol('x', real=True) 
resultado,error = integrate.quad(lambda x: f(x), inferior,superior)
print("\nResultado de la integral de F(x):",resultado)





