#practice compute the determinant and inverse of 2*2 matrix using numpy

import numpy as np

A=np.array([[5,3],[4,3]])
Det=np.linalg.det(A)

print("Determinant:\n",Det)

if Det!=0:
    Inv=np.linalg.inv(A)
    print("Inverse:\n",Inv)
else:
    print("Matrix is not invertible")