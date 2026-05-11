# # what is matrix decomposition?
# # process of breaking a matrix into simpler components to analyze or solve problems
# # singular value decomposition(SVD)
#     svd decomposes a matrix A into three matrivces
#     A=U*\(\Sigma \)*(transpose of V)
#         U:left signular vector(orthogonal matrix)
#         \(\Sigma \):Diagonal matrix of singular values(non-negative).
#         (transpose of V):Right singular vectors (orthogonal matrix).
#     Application of SVD
#     use in noise reduction in data sets,
#     in image compression.

# computing SVD in numpy
import numpy as np

A=np.array([[2,3],[1,4]])
U,S,VT=np.linalg.svd(A)
print("U:\n",U)
print("S:\n",S)
print("V Transpose:\n",VT)


