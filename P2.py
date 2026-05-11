#determinant and inverse of a matrix


#determinant ,is a scalar value that provides information about a matrix's properties
#only for square matrics
#det(A)=0 ,the matrix A is singular
#det(A)!=0,A is invertible

#Geometric interpretation
#for a 2 by 2 matrix, the determinant represents the scaling factor of the area formed by its column vector 
#formula for 2by 2 matrix 
#det= ad-bc

import numpy as np

A=np.array([[2,3],[1,4]])

determinant=np.linalg.det(A)

print("Determinant:",determinant)


#inverse of a matrix
#denoted as A power-1
#produt of a matrix and its inverse is the identity matrix:A*(A power -1) =i
#matrix is invertible only if det(A)!=0

# A power -1=(1/det(A))*transpose

inverse=np.linalg.inv(A)
print("Inverse of A:\n",inverse)


#eigenvalues and eigenvectors
#if A*V=lamda*V then
#V is a eigenvector
#Geometric interpretaion 
#eigenvectors point in the direction where the matrix transformation stretches or compresses vectors
#Eigenvalues indicate the factor of stretching or compression
#Matrix of size n*n has n ,n eighenvalues and eigenvectors
#eigenvalues can be real or complex
#for a symmetric matrix,eigenvalues are always real.
#computing eigen values and eigenvector in numpy



eigenvalues,eigenvector=np.linalg.eig(A)

print("Eigen value:\n",eigenvalues)
print("EigenVectors\n",eigenvector)

B=np.array([[4,2],[1,1]])
eigval,eigenvec=np.linalg.eig(B)
print("Eigen value:\n",eigval)
print("EigenVectors\n",eigenvec)



