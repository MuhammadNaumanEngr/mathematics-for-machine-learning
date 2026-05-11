#exercise 1:calculate determinant and inverse of a matrix

import numpy as np

A=np.array([[2,3,4],[4,5,6],[7,8,4]])

determinant=np.linalg.det(A)
inverse=np.linalg.inv(A)

print("Determinant\n",determinant)
print("Inverse\n",inverse)


#exercise 2:compute eigenvalue and eigenvector

B=np.array([[4,-2],[1,1]])
eignvals,eigvec=np.linalg.eig(B)

print("EigenValues\n",eignvals)
print("EigenVector\n",eigvec)


#exercise 3:perform singular value decomposition


C=np.array([[3,1,1],[-1,3,1],[1,1,3]])

U,S,VT=np.linalg.svd(C)

print("U:\n",U)
print("Singular values:\n",S)
print("v transpose:\n",VT)


#reconstruct the 
singma=np.zeros((3,3))
np.fill_diagonal(singma,S)
reconstructed=U @singma@VT
print("Reconstructed Matrix\n",reconstructed)


