#compute eigenvalues and eigenvector for larger matrices
#use svd to reduce the dimensionality of a dataset 
#verify the property of eigenvalues:det(A-lambda *I)=0
import numpy as np

A=np.array([[2,3,4],[4,5,6],[7,8,4]])

determinant=np.linalg.det(A)

eigenvalues,eigenvector=np.linalg.eig(A)

svd=np.linalg.svd(A)

if determinant==0:
    print("yes")
else:
    print("NO")