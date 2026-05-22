from scipy import integrate
import sympy as sp
from math import log,exp
verdad=True
def f(x):
    return 0.15*exp((-0.15)*(x-0.5))*log(1/(0.15*exp((-0.15)*(x-0.5))))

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


