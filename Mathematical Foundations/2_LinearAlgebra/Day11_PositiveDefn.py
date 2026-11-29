#Day 11 - Positive Definite Matrices
import numpy as np
A = np.array([
    [3.0, 1.0],
    [1.0, 2.0]
])
#1. check symmetry
print("symmetric: ", np.allclose(A, A.T))
#2. Eigenvalues
eigenvalues = np.linalg.eigvalsh(A)
print("Eigenvalues: ", eigenvalues)

#3. positive definitness test
is_positive_defn = np.all(eigenvalues>0)
print("Positive definite:", is_positive_defn)

# 4. Cholesky decomposition
L = np.linalg.cholesky(A)
print("L:\n", L)

# 5. Verify reconstruction
print("Reconstructed A:\n", L @ L.T)

# 6. Quadratic form
x = np.array([2.0, 1.0])
cost = x.T @ A @ x

print("Quadratic cost:", cost)

matrices = {
    "Positive definite": np.array([
        [3, 1],
        [1, 2]
    ], dtype=float),

    "Positive semidefinite": np.array([
        [1, 0],
        [0, 0]
    ], dtype=float),

    "Indefinite": np.array([
        [2, 0],
        [0, -1]
    ], dtype=float)
}

for name, M in matrices.items():

    eigenvalues = np.linalg.eigvalsh(M)

    if np.all(eigenvalues > 1e-10):
        result = "Positive definite"
    elif np.all(eigenvalues >= -1e-10):
        result = "Positive semidefinite"
    elif np.any(eigenvalues > 1e-10) and np.any(eigenvalues < -1e-10):
        result = "Indefinite"
    else:
        result = "Negative semidefinite or zero matrix"

    print(name, "->", result)

#Practice
#Part A - 

import numpy as np
import pandas as pd

# Define five symmetric matrices
matrices = {
    "Positive Definite": np.array([
        [4, 1],
        [1, 3]
    ]),

    "Positive Semidefinite": np.array([
        [2, 2],
        [2, 2]
    ]),

    "Negative Definite": np.array([
        [-4, 1],
        [1, -3]
    ]),

    "Indefinite": np.array([
        [2, 3],
        [3, -1]
    ]),

    "Singular": np.array([
        [1, 2],
        [2, 4]
    ])
}

# Selected test vectors
vectors = [
    np.array([1, 0]),
    np.array([0, 1]),
    np.array([1, 1]),
    np.array([1, -1])
]

def classify_matrix(A):
    eigenvalues = np.linalg.eigvalsh(A)
    tol = 1e-10

    if np.all(eigenvalues > tol):
        return "Positive Definite"
    elif np.all(eigenvalues >= -tol):
        return "Positive Semidefinite"
    elif np.all(eigenvalues < -tol):
        return "Negative Definite"
    elif np.all(eigenvalues <= tol):
        return "Negative Semidefinite"
    else:
        return "Indefinite"

# Analyze each matrix
for name, A in matrices.items():

    eigenvalues = np.linalg.eigvalsh(A)
    determinant = np.linalg.det(A)
    rank = np.linalg.matrix_rank(A)
    classification = classify_matrix(A)

    print("\n", "=" * 50)
    print("Matrix:", name)
    print(A)

    print("Determinant:", determinant)
    print("Eigenvalues:", eigenvalues)
    print("Rank:", rank)
    print("Classification:", classification)

    print("\nQuadratic Form Values:")

    for v in vectors:
        q = v.T @ A @ v
        print(f"Vector {v} -> Cost = {q:.4f}")

import numpy as np
from scipy.linalg import lu

# Test matrix
A = np.array([
    [4.0, 1.0],
    [1.0, 3.0]
])

# Reconstruction error function
def reconstruction_error(A, A_reconstructed):
    return np.linalg.norm(
        A - A_reconstructed, ord='fro'
    ) / np.linalg.norm(A, ord='fro')


# --------------------------------
# 1. LU DECOMPOSITION (SciPy)
# --------------------------------

P, L, U = lu(A)

A_lu = P @ L @ U

print("\nLU DECOMPOSITION")
print("L:\n", L)
print("U:\n", U)
print("P:\n", P)
print("Reconstructed A:\n", A_lu)
print("Error:", reconstruction_error(A, A_lu))


# --------------------------------
# 2. QR DECOMPOSITION (NumPy)
# --------------------------------

Q, R = np.linalg.qr(A)

A_qr = Q @ R

print("\nQR DECOMPOSITION")
print("Q:\n", Q)
print("R:\n", R)
print("Reconstructed A:\n", A_qr)
print("Error:", reconstruction_error(A, A_qr))


# --------------------------------
# 3. CHOLESKY DECOMPOSITION
# --------------------------------

L_chol = np.linalg.cholesky(A)

A_chol = L_chol @ L_chol.T

print("\nCHOLESKY DECOMPOSITION")
print("L:\n", L_chol)
print("Reconstructed A:\n", A_chol)
print("Error:", reconstruction_error(A, A_chol))


# --------------------------------
# 4. EIGENVALUE DECOMPOSITION
# --------------------------------

eigenvalues, V = np.linalg.eigh(A)

A_eigen = V @ np.diag(eigenvalues) @ V.T

print("\nEIGENVALUE DECOMPOSITION")
print("Eigenvalues:\n", eigenvalues)
print("Eigenvectors:\n", V)
print("Reconstructed A:\n", A_eigen)
print("Error:", reconstruction_error(A, A_eigen))

#Experiment with three weight matrices

import numpy as np
import pandas as pd

# Three different weight matrices
weights = {
    "Equal Weights": np.array([
        [1, 0],
        [0, 1]
    ]),

    "Higher Joint 1 Weight": np.array([
        [5, 0],
        [0, 1]
    ]),

    "Coupled Movement": np.array([
        [4, 1.5],
        [1.5, 2]
    ])
}

# Joint displacement samples
movements = [
    np.array([1, 1]),
    np.array([2, 1]),
    np.array([1, 2]),
    np.array([-1, 2]),
    np.array([2, -1])
]

# Calculate movement penalty
for name, A in weights.items():

    print("\n", "=" * 45)
    print("Weight Matrix:", name)
    print(A)

    for dq in movements:

        J = dq.T @ A @ dq

        print(
            f"Movement: {dq}, "
            f"Penalty: {J:.2f}"
        )

    print("Eigenvalues:", np.linalg.eigvalsh(A))


# Compare effect of diagonal weights
print("\nDIAGONAL WEIGHT EXPERIMENT")

dq = np.array([1, 1])

for weight in [1, 2, 5, 10, 20]:

    A = np.array([
        [weight, 0],
        [0, 1]
    ])

    J = dq.T @ A @ dq

    print(f"Joint 1 weight = {weight}, Cost = {J}")


# Compare effect of off-diagonal weights
print("\nOFF-DIAGONAL WEIGHT EXPERIMENT")

for coupling in [-1.5, 0, 1.5]:

    A = np.array([
        [4, coupling],
        [coupling, 2]
    ])

    dq = np.array([1, 1])

    J = dq.T @ A @ dq

    print(
        f"Coupling = {coupling}, "
        f"Cost = {J:.2f}"
    )


# Indefinite matrix experiment
print("\nINDEFINITE MATRIX EXPERIMENT")

A_bad = np.array([
    [1, 0],
    [0, -2]
])

test_movements = [
    np.array([1, 0]),
    np.array([0, 1]),
    np.array([1, 1])
]

print("Matrix:\n", A_bad)
print("Eigenvalues:", np.linalg.eigvalsh(A_bad))

for dq in test_movements:

    J = dq.T @ A_bad @ dq

    print(f"Movement: {dq}, Cost: {J}")

#visualization 

import numpy as np
import matplotlib.pyplot as plt

# Define three matrices

A_PD = np.array([
    [4, 1],
    [1, 2]
])

A_PSD = np.array([
    [2, 2],
    [2, 2]
])

A_IND = np.array([
    [2, 0],
    [0, -1]
])


# Create joint displacement grid
x = np.linspace(-3, 3, 200)
y = np.linspace(-3, 3, 200)

X, Y = np.meshgrid(x, y)


# Function to calculate quadratic cost
def quadratic_cost(A, X, Y):

    J = (
        A[0, 0] * X**2
        + 2 * A[0, 1] * X * Y
        + A[1, 1] * Y**2
    )

    return J


# Calculate cost surfaces
J_PD = quadratic_cost(A_PD, X, Y)
J_PSD = quadratic_cost(A_PSD, X, Y)
J_IND = quadratic_cost(A_IND, X, Y)


# --------------------------------
# 1. Positive Definite
# --------------------------------

plt.figure(figsize=(7, 5))

contours = plt.contour(
    X, Y, J_PD,
    levels=[1, 3, 5, 10, 15, 25, 35],
    cmap='viridis'
)

plt.clabel(contours, inline=True, fontsize=9)
plt.title("Positive Definite Matrix")
plt.xlabel("Joint 1 Displacement")
plt.ylabel("Joint 2 Displacement")
plt.axis("equal")
plt.grid()
plt.show()


# --------------------------------
# 2. Positive Semidefinite
# --------------------------------

plt.figure(figsize=(7, 5))

contours = plt.contour(
    X, Y, J_PSD,
    levels=[0.5, 2, 5, 10, 15, 25],
    cmap='viridis'
)

plt.clabel(contours, inline=True, fontsize=9)
plt.title("Positive Semidefinite Matrix")
plt.xlabel("Joint 1 Displacement")
plt.ylabel("Joint 2 Displacement")
plt.axis("equal")
plt.grid()
plt.show()


# --------------------------------
# 3. Indefinite Matrix
# --------------------------------

plt.figure(figsize=(7, 5))

contours = plt.contour(
    X, Y, J_IND,
    levels=[-8, -4, -2, -1, 0, 1, 2, 4, 8],
    cmap='coolwarm'
)

plt.clabel(contours, inline=True, fontsize=9)
plt.title("Indefinite Matrix")
plt.xlabel("Joint 1 Displacement")
plt.ylabel("Joint 2 Displacement")
plt.axis("equal")
plt.grid()
plt.show()

