# Lab 13- Norms and condition numbers

#Calculate the norms and condition numbers

import numpy as np

x = np.array([3, -4, 2])

print("L1 norm:", np.linalg.norm(x, 1))
print("L2 norm:", np.linalg.norm(x, 2))
print("L-infinity norm:", np.linalg.norm(x, np.inf))

A = np.array([
    [1, 2],
    [3, 4]
], dtype=float)

print("Frobenius norm:", np.linalg.norm(A, "fro"))
print("Induced L1 norm:", np.linalg.norm(A, 1))
print("Induced L2 norm:", np.linalg.norm(A, 2))
print("Induced L-infinity norm:", np.linalg.norm(A, np.inf))

print("Condition number:", np.linalg.cond(A, 2))

#comparing the well conditioned and ill-conditioned matrices
matrices = {
    "Well conditioned": np.eye(2),

    "Moderately conditioned": np.diag([1, 0.1]),

    "Ill conditioned": np.diag([1, 0.001]),

    "Highly ill conditioned": np.diag([1, 1e-8])
}

for name, A in matrices.items():
    print(name, np.linalg.cond(A))

#Comparing the solution sensitivity 
A = np.diag([1.0, 0.001])

b = np.array([1.0, 0.001])

delta_b = np.array([0.0, 0.0001])

x_original = np.linalg.solve(A, b)
x_perturbed = np.linalg.solve(A, b + delta_b)

relative_input_change = (
    np.linalg.norm(delta_b) / np.linalg.norm(b)
)

relative_solution_change = (
    np.linalg.norm(x_perturbed - x_original)
    / np.linalg.norm(x_original)
)

print("Original solution:", x_original)
print("New solution:", x_perturbed)
print("Relative input change:", relative_input_change)
print("Relative solution change:", relative_solution_change)
print("Condition number:", np.linalg.cond(A))