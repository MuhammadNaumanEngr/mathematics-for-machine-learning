#exercise1:compute derivatives of basic functions
import sympy as sp

#define a function

x=sp.Symbol('x')
f=x**3 - 5*x +7

#compute derivative
derivative=sp.diff(f,x)
print("Function:",f)
print("Derivative:",derivative)


