#Day 9 - Rank nullspace
import numpy as np
from scipy.linalg import null_space
A = np.array([
    [1. , 2. , 3.],
    [2., 4., 6.]
])
print("Matrix A: ", A)
rank = np.linalg.matrix_rank(A)
N = null_space(A)

print(rank)
print(N.shape[1])
print("Null space basis: ", N)

#every column of N should satisfy A@n = 0
print("Verification A @ N")
print(A@N)


assert rank + N.shape[1] == A.shape[1]
assert np.allclose(A @ N, 0, atol=1e-10)

J = np.array([
    [1., 0., 1.],
    [0., 1., 1.]
])

desired_velocity = np.array([1., 2.])

for t in [0., 0.5, 1., 2.]:
    q_dot = np.array([1-t, 2-t, t])
    actual_velocity = J @ q_dot

    print(
        f"t={t:.1f}, "
        f"joint velocity={q_dot}, "
        f"end-effector velocity={actual_velocity}"
    )

    assert np.allclose(
        actual_velocity,
        desired_velocity
    )

# Rank
def rank(A, tol = 1e-10):
    '''rank = number of singular values above tolerance'''
    s = np.linalg.svd(A, compute_uv=False)
    return int(np.sum(s>tol))
rank(A)

def nullity(A, tol=1e-10):
    """Nullity = number of columns - rank (rank-nullity theorem)."""
    return A.shape[1] - rank(A, tol)


def verify_rank_nullity(A, tol=1e-10):
    r, n = rank(A, tol), nullity(A, tol)
    ok_theorem = (r + n == A.shape[1])
    ok_numpy = (r == np.linalg.matrix_rank(A, tol))
    # null-space basis from SVD: right singular vectors with ~0 singular value
    _, s, Vt = np.linalg.svd(A)
    s_full = np.concatenate([s, np.zeros(A.shape[1] - len(s))])
    N = Vt[s_full <= tol].T
    ok_null = np.allclose(A @ N, 0, atol=1e-9) and N.shape[1] == n
    return r, n, ok_theorem and ok_numpy and ok_null, N

# Find the solution that minimizes the squared joint velocity norm
from scipy.optimize import minimize_scalar
def qdot1(t):
    return 2* (t-1)
def qdot2(t):
    return 3*(t-1)
def objective(t):
    return qdot1(t)**2 +qdot2(t)**2
result = minimize_scalar(objective, bounds=(0,2), method = 'bounded')

#Analytical Verification
t = 1.0
h = 1e-5

first_derivative = (
    objective(t + h) - objective(t - h)
) / (2 * h)

second_derivative = (
    objective(t + h) - 2 * objective(t)
    + objective(t - h)
) / h**2

print("Optimal t:", result.x)
print("Minimum squared norm:", result.fun)
print("First derivative at t=1:", first_derivative)
print("Second derivative at t=1:", second_derivative)

if abs(result.x - 1) < 1e-4 and second_derivative > 0:
    print("Verified: Minimum occurs at t = 1")
