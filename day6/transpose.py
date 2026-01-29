import numpy as np
#matrix = np.array([[1,2,3],[4,5,6],[7,8,9]])
matrix=[[1,2,3],[4,5,6],[7,8,9]]
# a=matrix.T
# print(a)
a=[[]]
real = [[num for num in row] for row in matrix]
print(real)
#[ for row in matrix for num in row]
transpose=[[row[i] for row in matrix] for i in range(len(matrix[0]))]
print(transpose)