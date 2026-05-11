# optimization concepts
# local vs blobal minima
# local minimum is a point where function as a lower value than neighborhood points ,
# global minimum is the absolute lowest point of function across its entire domain

# convex functions
# ensure that any local minimum is also a global minimum
# Non convex functions in ml
# most neural network loss functions


# what is stochastic gradient descent?
# optimization algogrithm that uses random subsets (mini-batches )of the data to compute gradients and update parameters

# why use SGD?
# variants of SGD
#     mini-batch SGD
#     momentum
#     adam optimizer
    

# Exeercise1 :calculate integrals of simple functions
import sympy as sp

#define a function

x=sp.symbols('x')
f=sp.exp(-x)

#compute indefinite integral

indefinit_integral=sp.integrate(f,x)
print("Indefinite integral:",indefinit_integral)

#compute definite integrak

definite_integral=sp.integrate(f, (x,0,sp.oo))

print("Definite Integral:",definite_integral)

