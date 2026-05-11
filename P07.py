#exercise 2:compute Gradients
import sympy as sp
# Define a multivaiable function

x,y=sp.symbols('x y')
f=x**2 +3*y**2 -4*x*y

#compute partial derviatives

gradi_x=sp.diff(f,x)
gradi_y=sp.diff(f,y)

print("Gradients:")
print("Grad x:",gradi_x)
print("Grad y:",gradi_y)
