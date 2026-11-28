# Day 7 Solving equations and understanding Determinants, inverses and ranks

#calculating determinant
import numpy as np
A = np.array([
    [2, 1],
    [1, 3]
])
det = np.linalg.det(A)
print("Determinant: ", det)

#Identify singular and non-singular matrices
A = np.array([
    [2, 1],
    [1, 3]
])
det = np.linalg.det(A)
if det == 0:
    print("Matrix A is singular")
else:
    print("Matrix A is non-singular")

#calculating inverse
A = np.array([
    [2, 1],
    [1, 3]
])
A_inverse = np.linalg.inv(A)
print("Inverse of A:\n", A_inverse)
print("Verification: ", A@A_inverse)

#calculating rank
A = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
rank = np.linalg.matrix_rank(A)
print("Rank of A: ", rank)

#Solving simultaneous equations
A = np.array([
    [2, 1],
    [1, 3]
])
B = np.array([10, 15])
solution = np.linalg.solve(A, B)
print("solution of the equations: ", solution)

#Solving LU decomposition 
#use SciPy library for solving LU Decomposition 

import numpy as np
from scipy.linalg import lu
A = np.array([[4, 3], [6, 3]], dtype=float)
P, L, U = lu(A)
print("P:\n", P)
print("L:\n", L)
print("U:\n", U)
print("Verification: ", P@L@U)

#Build a small python function that accepts a matrix and solves a linear system of equations Ax = b using LU decomposition. The function should return the solution vector x.
def solve_linear_system_lu(A, b):
    from scipy.linalg import lu, solve_triangular
    P, L, U = lu(A)
    # Solve Ly = Pb
    y = solve_triangular(L, np.dot(P, b), lower=True)
    # Solve Ux = y
    x = solve_triangular(U, y, lower=False)
    return x
A = np.array([[4, 3], [6, 3]], dtype=float)
b = np.array([10, 15], dtype=float)
solution = solve_linear_system_lu(A, b)
print("Solution of the linear system Ax = b using LU decomposition: ", solution)
