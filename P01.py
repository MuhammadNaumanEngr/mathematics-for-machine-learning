#exercise 2:implement Matrix-vector multiplication
import numpy as np

#create matrix and vector


M=np.array([[1,2,3],[4,5,6],[7,8,9]])
#vector is one row and one column
V=np.array([1,0,-1])

#matrix vector multiplication
#use dot as multiplication
result=np.dot(M,V)
print("Matrix-vector multiplication:\n",result)