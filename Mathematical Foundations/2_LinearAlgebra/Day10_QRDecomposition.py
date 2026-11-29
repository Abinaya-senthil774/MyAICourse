#Day 9 - Gram Schmidt and QR decmposition

import numpy as np

#vector projection
a = np.array([2.0, 1.0])
b = np.array([3.0, 4.0])
projection = (np.dot(a, b) / np.dot(a, a)) * a
residual = b- projection

print("projection: " ,projection)
print("residual: ", residual)
print("Orthogonality check: ", np.dot(a, residual))

#Gram_schmidt from scratch

import numpy as np

def gram_schmidt(A, tolerance=1e-12):
    """
    Classical Gram-Schmidt for independent columns.
    Returns an orthonormal basis Q.
    """
    A = np.asarray(A, dtype=float)

    columns = []

    for j in range(A.shape[1]):
        v = A[:, j].copy()

        for q in columns:
            v -= np.dot(q, A[:, j]) * q

        norm = np.linalg.norm(v)

        if norm < tolerance:
            raise ValueError(
                "Columns are dependent or nearly dependent."
            )

        columns.append(v / norm)

    return np.column_stack(columns)


A = np.array([
    [1., 1.],
    [1., 0.],
    [0., 1.]
])

Q = gram_schmidt(A)
R = Q.T @ A

print("Q:\n", Q)
print("R:\n", R)
print("Reconstructed A:\n", Q @ R)

print("Q.T @ Q:\n", Q.T @ Q)

assert np.allclose(Q.T @ Q, np.eye(2))
assert np.allclose(Q @ R, A)

#Least squares fitting using QR

x = np.array([0., 1., 2., 3., 4.])
y = np.array([1.1, 2.9, 5.2, 6.8, 9.1])
A = np.column_stack([x, np.ones_like(x)])
Q, R = np.linalg.qr(A, mode = "reduced")
theta = np.linalg.solve(R, Q.T @ y)
m,c = theta
prediction = A @ theta
residual = y - prediction

print("Estimated slope:", m)
print("Estimated intercept:", c)
print("Residual sum of squares:", np.sum(residual**2))

# Independent comparison
theta_numpy, *_ = np.linalg.lstsq(A, y, rcond=None)

print("NumPy least-squares result:", theta_numpy)

assert np.allclose(theta, theta_numpy)
