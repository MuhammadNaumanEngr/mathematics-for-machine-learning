#exercise 1:calculate probabilities using Bayes'Theorem

#problem 
# A disease affects 1% of a population
# A test is 95% accurate for diseased individuals and 98% accurate for non-diease
# find the probability of having the disease given a positive test result

def bayes_theorem(prior,sensitivity ,specificity):
    evidence=(sensitivity*prior)+(1-specificity)*(1-prior)
    posterior=(sensitivity*prior)/evidence
    return posterior

prior=0.01
sensitivity=0.95 #True positive rate
specificity=0.90 #True negative rate

posterior=bayes_theorem(prior,sensitivity,specificity)

print("Probability of Disease given positive test:",posterior)

