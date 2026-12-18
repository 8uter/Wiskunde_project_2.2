import control as ct
import numpy as np

# constanten bepalen
d = 0.02
l = 0.6
rho = 700
m_p = rho * d**2 * l
I_cm = (1/12* m_p * (d**2 + l**2))
I = I_cm + m_p * l**2/4
g = 9.81


M = np.array([[I+3/2*m_p*l**2,  m_p*l**2/2],
              [I+m_p*l**2/2,    I]])
G = np.array([[3/2*m_p*g*l,     0],
                [m_p*g*l/2,      m_p*g*l/2]])
h = np.array([1, 0])

MinvG = np.linalg.solve(M, G)   # 2x2
Minvh = np.linalg.solve(M, h)   # lengte 2

matrix_A = np.array([
    [0,           1, 0,           0],
    [MinvG[0, 0], 0, MinvG[0, 1], 0],
    [0,           0, 0,           1],
    [MinvG[1, 0], 0, MinvG[1, 1], 0],
])

matrix_B = np.array([[0],
              [Minvh[0]],
              [0],
              [Minvh[1]]])


print(matrix_A)
print(" ")
print(matrix_B)
print("eigenvalues of A are:")
print(np.linalg.eigvals(matrix_A))