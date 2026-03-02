import numpy as np
# NumPy is a python library used for numerical computing.
# Numpy handles arrays and matrices efficiently thus makes working with numbers fast and easy.

# Question_one
X = np.array([[25, 2], [5, 26], [3, 7]]) 
# (a)shape  
# shape returns the dimensions of the array
print("Shape of X :", X.shape)



# b)
# transpose
# the transpose operation rearranges rows and columns,
print(X.transpose())

# c) new n-darray
C = np.array([[25, 2], [5, 26], [3,7]])
print("Generated array:", C)
scaled_C = 3 * C
print("scaled matrix (C * 3):\n", scaled_C)




#(d) multiplication of matrices X and A
# under multiplication in matrices, we multiply a row by column
X = np.array([[25, 2], [5, 26], [3, 7]])
A = np.array([[3, 4], [5, 6], [7, 8]])
# D = X.dot(A)
# print(D)



# e) Inverse of multiplication result 
# print(D.inv())






