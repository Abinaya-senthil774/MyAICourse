# Day 15 - SVD

import numpy as np

A = np.array([
    [1, 0],
    [0, 2],
    [0, 0]
], dtype=float)

U, s, VT = np.linalg.svd(A, full_matrices=False)

Sigma = np.diag(s)
A_reconstructed = U @ Sigma @ VT

print("U:\n", U)
print("Singular values:", s)
print("VT:\n", VT)
print("Reconstructed A:\n", A_reconstructed)

# SVD reconstruction and numerical verification
A = np.array([
    [1.0, 2.0],
    [0.0, 2.0], 
    [0.0, 0.0]
])
U, s, VT = np.linalg.svd(A, full_matrices=False)
sigma = np.diag(s)
A_hat = U @ sigma @ VT
print("Singular values:", s)
print("Reconstruction error:",
      np.linalg.norm(A - A_hat, ord="fro"))

print("U orthogonality error:",
      np.linalg.norm(U.T @ U - np.eye(U.shape[1])))

print("V orthogonality error:",
      np.linalg.norm(VT @ VT.T - np.eye(VT.shape[0])))= U @ sigma @ VT

#Calculate numerical rank and condition number
def svd_diagnostics(A):
    U, s, VT = np.linalg.svd(A, full_matrices = False)
    m, n = A.shape
    tolerance = max(m, n) * np.finfo(float).eps * s[0]
    rank = np.sum(s > tolerance)
    if rank < min(m, n):
        condition_number = np.inf
    else:
        condition_number = s[0] / s[-1]
    return {
        "singular_values": s,
        "rank": rank,
        "condition_number": condition_number,
        "tolerance": tolerance
    }


A = np.array([
    [1, 2],
    [2, 4],
    [3, 6]
], dtype=float)

print(svd_diagnostics(A)) 

#pseudoinverse from SVD
def pseudoinverse_svd(A, rcond=1e-12):
    U, s, VT = np.linalg.svd(A, full_matrices=False)

    threshold = rcond * s[0]
    s_inv = np.array([
        1 / value if value > threshold else 0
        for value in s
    ])

    return VT.T @ np.diag(s_inv) @ U.T


A = np.array([
    [1, 2],
    [2, 4],
    [3, 6]
], dtype=float)

A_pinv = pseudoinverse_svd(A)

print("Manual pseudoinverse:\n", A_pinv)
print("NumPy pseudoinverse:\n", np.linalg.pinv(A))

#Low rank approximation usinf SVD
import matplotlib.pyplot as plt

A = np.array([
    [4, 1, 1],
    [1, 3, 1],
    [1, 1, 2]
], dtype=float)

U, s, VT = np.linalg.svd(A, full_matrices=False)

for r in [1, 2, 3]:
    A_r = U[:, :r] @ np.diag(s[:r]) @ VT[:r, :]

    error = np.linalg.norm(A - A_r, ord="fro")
    retained_energy = np.sum(s[:r]**2) / np.sum(s**2)

    print(f"Rank {r}")
    print("Reconstruction error:", error)
    print("Retained energy:", retained_energy)

#Implement point cloud alignment using SVD
def align_point_clouds(P, Q):
    """
    Find R and t such that Q ~= P @ R.T + t.
    P and Q are N x 3 arrays of corresponding points.
    """
    p_mean = P.mean(axis =0)
    q_mean = Q.mean(axis =0)
    Pc = P-p_mean
    Qc = Q-q_mean
    H= Pc.T @ Qc
    U, s, VT = np.linalg.svd(H)
    V = VT.T
    correction = np.eye(3)
    correction[2, 2] = np.linalg.det(V @ U.T)

    R = V @ correction @ U.T
    t = q_mean - p_mean @ R.T

    return R, t


P = np.array([
    [0, 0, 0],
    [1, 0, 0],
    [0, 1, 0],
    [1, 1, 0],
    [0.5, 0.5, 1]
], dtype=float)

angle = np.pi / 2

R_true = np.array([
    [np.cos(angle), -np.sin(angle), 0],
    [np.sin(angle),  np.cos(angle), 0],
    [0, 0, 1]
])

t_true = np.array([2, 3, 1])

Q = P @ R_true.T + t_true

R_est, t_est = align_point_clouds(P, Q)

print("True rotation:\n", R_true)
print("Estimated rotation:\n", R_est)
print("True translation:", t_true)
print("Estimated translation:", t_est)

Q_est = P @ R_est.T + t_est
rmse = np.sqrt(np.mean(np.sum((Q - Q_est)**2, axis=1)))

print("Alignment RMSE:", rmse)

    

