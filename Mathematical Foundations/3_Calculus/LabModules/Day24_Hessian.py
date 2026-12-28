#Calculating Hessian with Numpy 
import numpy as np
# Robot Trajectory Cost Function
def cost(x):
    a, b = x
    return (
        3*a**2
        + 2*b**2
        +2*a*b
        -12*a
        -8*b
        +20
    )
def gradient(x):
    a,b = x
    return np.array([6*a + 2*b -12,
                     2*a + 4*b -8 ])
def hessian_analytical(x):
    return np.array([
        [6, 2], 
        [2, 4]
        ],dtype = float)

# Evaluate at the stationary point
x = np.array([1.6, 1.2])

print("Cost:", cost(x))
print("Gradient:", gradient(x))
print("Hessian:")
print(hessian_analytical(x))

print("Hessian eigenvalues:",
      np.linalg.eigvalsh(hessian_analytical(x)))

print("Hessian determinant:",
      np.linalg.det(hessian_analytical(x)))

# Hessian Numerical 

import numpy as np

def numerical_hessian(func, x, h=1e-4):
    x = np.array(x, dtype=float)
    n = len(x)

    H = np.zeros((n, n))
    f0 = func(x)

    for i in range(n):
        ei = np.zeros(n)
        ei[i] = h

        # Diagonal second derivative
        H[i, i] = (
            func(x + ei)
            - 2*f0
            + func(x - ei)
        ) / h**2

        # Mixed second derivatives
        for j in range(i + 1, n):
            ej = np.zeros(n)
            ej[j] = h

            value = (
                func(x + ei + ej)
                - func(x + ei - ej)
                - func(x - ei + ej)
                + func(x - ei - ej)
            ) / (4*h**2)

            H[i, j] = value
            H[j, i] = value

    return H


x = np.array([1.6, 1.2])

H_num = numerical_hessian(cost, x)
H_true = hessian_analytical(x)

print("Numerical Hessian:\n", H_num)
print("Analytical Hessian:\n", H_true)

print("Maximum absolute error:",
      np.max(np.abs(H_num - H_true)))

# Using symPy
import sympy as sp
a, b = sp.symbols("a b")
J = (
    3*a**2
    + 2*b**2
    + 2*a*b
    - 12*a
    - 8*b
    + 20
)
variables = [a, b]
#First order derivatives
grad = sp.Matrix([
    sp.diff(J, variable)
    for variable in variables
])

H = sp.hessian(J, variables)

print("Gradient: ")
sp.pprint(grad)
print("Hessian: ")
sp.pprint(H)
print("Hessian at stationary points: ")
sp.pprint(H.subs({a: 1.6, b: 1.2}))
