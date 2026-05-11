# #probability basics
#     conditional probability 
#     the probability of an event A given that event B has occurred
#     P(A|B)=P(A UNION B)/P(B)
    
#     bayes Theorem
#     P(A|B)=(P(B|A)P(A))/P(B)
    
    
def bayes_theorem(prior,likelihood,evidence):
    return (likelihood*prior)/evidence

#common probability distributions

# Gaussian (normal)distribution
#     bell shaped cuve with mean and standard deviation
    
    
import numpy as np

import matplotlib.pyplot as plt

# mu,sigma=0,1
# x=np.linspace(-4,4,100)
# y=(1/(np.sqrt(2*np.pi*sigma**2)))* np.exp(-0.5*((x-mu)/sigma)**2)

# plt.plot(x,y)
# plt.title("Gaussian Distribution")

# plt.show()


# Bernaulli distribution
#     describes outcomes of a binary experiment
#     p(X=1)=p, P(X=0)=1-p
    
    
# p=0.6
# plt.bar([0,1],[1-p,p],color="blue")
# plt.title("Bernoulli Distribution")
# plt.xticks([0,1],labels=["0 (failure)","1 (success)"])
# plt.show()


from scipy.stats import binom

# binomial distribution 
#     models the number of succsesses in n independent bernoulli trials
#     P(X=K)=....
n, p=10,0.5
x=np.arange(0,n+1)
y=binom.pmf(x,n,p)
plt.bar(x,y,color="green")
plt.title("Binomial Distribution")
plt.show()


# poisson distribution 
#     models the number of events in fixed interval of time or space

from scipy.stats import poisson

lam=3
x=np.arange(0,10)
y=poisson.pmf(x,lam)
plt.bar(x,y,color="orange")
plt.title("Poisson Distribution")
plt.show()


# application in Machine learning
#     Gaussian distribution
#     used in gaussian Naive bayes and kernel density estimation
#     Bernoulli Distribution:
#         models binary classification problems(spam,or not spam emails)
#     Binomial Distribution:
#         used in logistic regression to model binary outcomes.
#     Poisson Distribution
#     Models count data