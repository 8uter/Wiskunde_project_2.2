import control as ct
import numpy as np

# constanten bepalen
k1=100
k2=100
rho=700
size1=0.2
size2=0.2
c1=0
c2=-1
m1=rho*size1**3
m2=rho*size2**3

# matrixes vormen
matrix_A = np.array([[0,1,0,0],
                    [-(k1+k2)/m1,-(c1+c2)/m1, k2/m1, c2/m1],
                    [0,0,0,1],
                    [k2/m2, c2/m2,-k2/m2, -c2/m2]])
matrix_B = np.array([[0], 
                     [1/m1], 
                     [0], 
                     [0]])
print("eigenvalues of A are:")
print(np.linalg.eigvals(matrix_A))