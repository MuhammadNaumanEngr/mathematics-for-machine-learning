import numpy as np

#dataset 
data=[10,20,30,40,50]

#calculate stats ,mean,vairance,standard deviation

mean=np.mean(data)
variance=np.var(data)
std_dev=np.std(data)

print("Mean:",mean)
print("Vaiance:",variance)
print("standard deviation:",std_dev)

#exercise 2: perform a T-test
from scipy.stats import ttest_ind

#sample datasets

group1=[2.1,2.5,3.0,3.2]
group2=[1.8,2.0,2.4,2.7,2.9]

#perform t test
t_stat,p_value=ttest_ind(group1,group2)

print("T-statistic:",t_stat)
print("P-value:",p_value)

#interpretation
alpha=0.05
if p_value<alpha:
    print("Reject the null hypothesis : significant difference")
else:
    print("Failt to reject the null hypothesis :no significant difference")
    
    
    
# additional practice 
#     visualize the distribution of data and highlight mean,median,and mode using Matplotlib
#     perform hypothesis testing on real-world datasets,(e.g:comparing exam scores of two groups)

