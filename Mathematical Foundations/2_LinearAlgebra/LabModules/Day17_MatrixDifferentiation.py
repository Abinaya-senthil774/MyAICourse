# Day 17 - Matrix and vector differentiation

# Gradient and hessian using NumPy

import numpy as np

def objective(x):
    a, b = x
    return a**2 + 3*a*b + 2*b**2


def analytical_gradient(x):
    a, b = x

    return np.array([
        2*a + 3*b,
        3*a + 4*b
    ])


def analytical_hessian(x):
    return np.array([
        [2.0, 3.0],
        [3.0, 4.0]
    ])


x = np.array([1.0, 2.0])

print("Objective:", objective(x))
print("Gradient:", analytical_gradient(x))
print("Hessian:\n", analytical_hessian(x))

#Numerical gradient using central differences

def numerical_gradient(f, x, h=1e-5):
    x = np.asarray(x, dtype=float)
    grad = np.zeros_like(x)

    for i in range(len(x)):
        x_plus = x.copy()
        x_minus = x.copy()

        x_plus[i] += h
        x_minus[i] -= h

        grad[i] = (
            f(x_plus) - f(x_minus)
        ) / (2 * h)

    return grad


x = np.array([1.0, 2.0])

g_analytical = analytical_gradient(x)
g_numerical = numerical_gradient(objective, x)

print("Analytical:", g_analytical)
print("Numerical:", g_numerical)

print("Error:", np.linalg.norm(
    g_analytical - g_numerical
))

# Numerical jacobian

def robot_position(q, L1=1.0, L2=1.0):
    theta1, theta2 = q

    x = (
        L1 * np.cos(theta1)
        + L2 * np.cos(theta1 + theta2)
    )

    y = (
        L1 * np.sin(theta1)
        + L2 * np.sin(theta1 + theta2)
    )

    return np.array([x, y])


def numerical_jacobian(f, q, h=1e-6):
    q = np.asarray(q, dtype=float)

    output_size = len(f(q))
    input_size = len(q)

    J = np.zeros((output_size, input_size))

    for i in range(input_size):
        q_plus = q.copy()
        q_minus = q.copy()

        q_plus[i] += h
        q_minus[i] -= h

        J[:, i] = (
            f(q_plus) - f(q_minus)
        ) / (2 * h)

    return J


q = np.array([
    0.0,
    np.pi / 2
])

print(numerical_jacobian(robot_position, q))

#Gradient descent from scratch
import numpy as np

def cost(x):
    return x[0]**2 + 3*x[0]*x[1] + 2*x[1]**2


def gradient(x):
    a, b = x

    return np.array([
        2*a + 3*b,
        3*a + 4*b
    ])


def gradient_descent(
    initial,
    learning_rate,
    iterations
):
    x = np.array(initial, dtype=float)
    history = []

    for step in range(iterations):
        value = cost(x)
        grad = gradient(x)

        history.append(value)

        x = x - learning_rate * grad

    return x, history


initial = [2.0, -1.0]

solution, history = gradient_descent(
    initial=initial,
    learning_rate=0.05,
    iterations=100
)

print("Final parameters:", solution)
print("Final cost:", cost(solution))

#Implement the trajectory gradient
import numpy as np

def trajectory_cost(X, X_ref, lam):
    X = np.asarray(X, dtype=float)
    X_ref = np.asarray(X_ref, dtype=float)

    difference = X - X_ref
    smoothness = np.diff(X)

    return (
        0.5 * np.sum(difference**2)
        + 0.5 * lam * np.sum(smoothness**2)
    )


def trajectory_gradient(X, X_ref, lam):
    X = np.asarray(X, dtype=float)
    X_ref = np.asarray(X_ref, dtype=float)

    N = len(X)

    D = np.zeros((N - 1, N))

    for i in range(N - 1):
        D[i, i] = -1
        D[i, i + 1] = 1

    L = D.T @ D

    return X - X_ref + lam * L @ X


def optimize_trajectory(
    X_ref,
    lam=1.0,
    learning_rate=0.1,
    iterations=500
):
    X = np.zeros_like(X_ref, dtype=float)
    history = []

    for _ in range(iterations):
        history.append(
            trajectory_cost(X, X_ref, lam)
        )

        grad = trajectory_gradient(
            X, X_ref, lam
        )

        X -= learning_rate * grad

    return X, history


X_ref = np.array([0., 1., 3., 4.])

X_opt, history = optimize_trajectory(
    X_ref,
    lam=1.0,
    learning_rate=0.1
)

print("Reference:", X_ref)
print("Optimized trajectory:", X_opt)
print("Final cost:", history[-1])