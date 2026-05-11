# measures of central tendency and dispersion

# Central Tendency 
#     mean:The average value of dataset 
#     Median:The middle value when data is sorted
#     Mode:The most frequently occurring value

from statistics import mode
    
data=[10,20,30,40,50]
mean=sum(data)/len(data)
print("Mean:",mean)

sorted_data=sorted(data)
median=(sorted_data[len(data)//2]
        if len(data)%2!=0 
        else (sorted_data[len(data)//2-1] + sorted_data[len(data)//2]) / 2
)

print("Median:",median)

print("mode:",mode(data))


#Dispersion
    #variance:The average squared deviation from mean

variance=sum((x - mean)**2 for x in data)/ len(data)

print("Variance:",variance)

#standard deviation :the square root of variance,indicating the spread of data,python copy code

std_dev=variance**0.5
print("Standard Deviation:",std_dev)

#hypothesis Testing
# what is hypothesis testing
#     steps formulate hypotheses
#         null hypothesis
#         alternative hypothesis
#         calculate test statistic
#         determine P-ValueError
#         interpret results
        
# confidence intervals and statistical significance
#     confidence interval
#         range of values within which true populationn parameter is expected to lie
#         x:sample
#         z:z-score
#         s:standard deviation
        
import scipy.stats as stats

data=[10,20,30,40,50]
mean=sum(data)/len(data)

variance=sum((x - mean)**2 for x in data)/ len(data)

std_dev=variance**0.5

sample_mean=mean
z_score=1.96

ci=(sample_mean-z_score*(std_dev/len(data)**0.5),(sample_mean+z_score*(std_dev/len(data)**0.5)))

print("95% Confidence Interval:",ci)


