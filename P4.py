# # what are derivatives?
# #     Measures the rate at which a function changes with respect to its input 
# #     for a function f(x),the derivative f'(x) indicates the slope of the tangent line at a point x
# # Role in optimization

# #common derivatives
# for f(x)=x power 2 ,f(x)=2x
# f(x)=sin(x),f(x)=cos(x).

import sympy as sp

# x=sp.Symbol('x')
# f=x**2

# derivative =sp.diff(f,x)

# print("Derivative:",derivative)

x,y=sp.symbols('x y')
f=x**2 +y**2
grad_x=sp.diff(f,x)
grad_y=sp.diff(f,y)

print("Partial derivatives:",grad_x,grad_y)


# Gradient descent?
# iterative optimization algorithm used to minimize a function
# updates parameters in the direction of negative gradient to find the minimum
# update rule: \(\theta \)= \(\theta \)-alpha rate of change of f( \(\theta \))

#  \(\theta \):parameters of model
#  alpha :learning rate (step size)

# why is gradient descent important in machine learning?


