#explore special Matrices

import numpy as np

#identity matrix
#liek [1 0 0]
#     [0 1 0]
#     [0 0 1]
#identity matrix(i)
#I.A=A
I=np.eye(3)
A=np.array([[1,2,3],[4,5,6],[7,8,9]])
print("A X I:\n",np.dot(A,I))



#diagonal and zero matrix


D=np.diag([1,7,9])
Z=np.zeros((3,3))


print("Diagonal matix:\n",D)
print("Zero matrix:\n",Z)




