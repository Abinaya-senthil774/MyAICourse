#Day 14 - Eigen vectors, values, and diagnolization

#Eigen values and eigen vectors from scratch
import numpy as np

def eigenvalues_2x2(A):
    a, b = A[0]
    c, d = A[1]

    trace = a + d
    determinant = a*d - b*c

    discriminant = trace**2 - 4*determinant

    if discriminant < 0:
        return np.roots([1, -trace, determinant])

    lambda_1 = (trace + np.sqrt(discriminant)) / 2
    lambda_2 = (trace - np.sqrt(discriminant)) / 2

    return np.array([lambda_1, lambda_2])


A = np.array([
    [4, 1],
    [2, 3]
], dtype=float)

print(eigenvalues_2x2(A))
print(np.linalg.eigvals(A))

#Eigen vector calculation using numpy
eigenvalues, eigenvectors = np.linalg.eig(A)

print("Eigenvalues:")
print(eigenvalues)

print("Eigenvectors:")
print(eigenvectors)

for i in range(len(eigenvalues)):
    v = eigenvectors[:, i]
    lam = eigenvalues[i]

    error = np.linalg.norm(A @ v - lam * v)

    print("Eigenvalue:", lam)
    print("Eigenvector:", v)
    print("Verification error:", error)

#Diagonalization of a matrix
P = eigenvectors
D = np.diag(eigenvalues)

A_reconstructed = P @ D @ np.linalg.inv(P)

print("Original A:")
print(A)

print("Reconstructed A:")
print(A_reconstructed)

print(
    "Reconstruction error:",
    np.linalg.norm(A - A_reconstructed)
)


#Robot vibration analysis
import numpy as np

M = np.eye(2)

K = np.array([
    [2, -1],
    [-1, 1]
], dtype=float)

# Because M = I, solve the ordinary eigenvalue problem
eigenvalues, modes = np.linalg.eigh(K)

natural_frequencies = np.sqrt(eigenvalues)
frequencies_hz = natural_frequencies / (2 * np.pi)

print("Eigenvalues:", eigenvalues)
print("Mode shapes:\n", modes)
print("Natural frequencies:", natural_frequencies)
print("Frequency in Hz:", frequencies_hz)

#robotic control stability simulation
import numpy as np
import matplotlib.pyplot as plt

A = np.array([
    [0.8, 0],
    [0, 1.1]
])

x = np.array([1.0, 1.0])

history = [x.copy()]

for k in range(50):
    x = A @ x
    history.append(x.copy())

history = np.array(history)

plt.plot(history[:, 0], label="State 1")
plt.plot(history[:, 1], label="State 2")

plt.xlabel("Time step")
plt.ylabel("State value")
plt.title("Discrete-time robot system")
plt.legend()
plt.grid()
plt.show()