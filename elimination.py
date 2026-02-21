'''

A=[[2, 1], [1, 3]]
N=len(A)
A=[N,N] #N is the number of rows, columns in the matrix A
b=[N] #N is the number of rows in the vector b
def gaussian_elimination(A, b): #solve Ax = b

    for i in range(N): #i is top row
        A[i][0]/= A[i][0] #make the diagonal element 1
        b[i]/= A[i][i] #divide the corresponding element in b
        for  j in range(N): #j is now we are making 0
            factor = A[j][i] / A[i][i] 
            for k in range(i, A): # k is now what we are making 0
                A[j][k] -= factor * A[i][k]
            b[j] -= factor * b[i]
    
    # Back substitution
    x = [0 * A
    for i in range(A-1, -1, -1):
        x[i] = (b[i] - sum(A[i][j] * x[j] for j in range(i+1, A))) / A[i][i]
    
    return x

    '''
import numpy as np
from numpy import empty

A=np.array([[2, 1], [1, 3]])
b=np.array([8, 19])
N= len(A)
for m in range(N):
    div=A[m][m]
    #divide by the diagonal element
    A[m:]/=div
    b[m]/=div
    for n in range(m+1, N):
        multiply=A[n][m]
        A[n,:]-=multiply*A[m,:]
        b[n]-=multiply*b[m]

# Back substitution
x = empty(N,float)
for m in range(N-1, -1, -1):
    x[m] =b[m] 
    for n in range(m+1, N):
        x[m]-=A[m][n]*x[n]
print(x)