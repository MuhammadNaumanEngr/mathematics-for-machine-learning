#what are integrals
# compute area under a curve,representding accumulation
# the dfinite integral of f(x)from a to b

# application of ml
# probability distributions
# cost functions

import sympy as sp

x=sp.symbols('x')
f=x**2

definite_integral=sp.integrate(f, (x,0,2))

indefinite_integral=sp.integrate(f,x)
print("Definite integral:",definite_integral)
print("indefinitive integral:",indefinite_integral)