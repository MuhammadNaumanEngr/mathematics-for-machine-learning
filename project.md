applying linear algebra,calculus,statistics
    linear algebra:linear regresssion aims to fit a line or hyperplane to minimize the error between predicution and actual value
    mathematical model:
        y=X.theta
        xfeature matrix(with bias term) theta:parameters(weights and bias)y:predicted values
    calculus:
        optimization of theta involves minimizing the loss function
        gradient of theta
    statistics:
        metrics like mean sqaured error(MSE) and R**2 are used to evaluate model performance
using gradient descent for parameter optimization
    gradient descent algorithm:goes something like this where it iteratively update theta using theta equal to theta minus alpha times del of j 
    iteratively update theta using theta:=theta-alpha .j .
    
    where alpha is the learning rate that controls step size
    key steps:
        initialize parameters(theta)
        compute gradients
        update parameters using gradient descent rule

Evaluating the model using statistical metrics 
    Mean squared ERROR(MSE)
    measures the average squared error
    R-squared(R**2)
    measure how well the regression line explains the variation variance in the data.
    

# task 1:implement the mathematical formula for linear regression
# task2:use gradient descent to optimize the model parameters
# task 3:calculate evaluation metrices
