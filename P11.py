# Exercise 2:plot and explore different probability distributions

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm,binom,poisson

# #Gaussian Distribution
# x=np.linspace(-4,4,100)
# y=norm.pdf(x,loc=0,scale=1)
# plt.plot(x,y,label="Gaussian")
# plt.title("Gaussian Distribution")
# plt.show()

#Binomial Distribution
n,p=10,0.5
x=np.arange(0,n+1)
y=binom.pmf(x,n,p)
plt.bar(x,y,label="Binomial")
plt.title("Binomial Distribution")
plt.show()

#poisson distribution

lam=3
x=np.arange(0,10)
y=poisson.pmf(x,lam)
plt.bar(x,y,label="Poisson")
plt.title("Poisson Distribution")
plt.show()

# #addition practice 
#     create and visualize a multinomial distribution for multi-class data
#     compare Gaussian and uniform distributions for continuous data
#     use probability distribution to simulate and anlyze realworld datasets