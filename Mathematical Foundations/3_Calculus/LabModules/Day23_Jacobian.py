import numpy as np
def f(x):
    a, b = x
    f1 = a**2 + 3*b
    f2 = 2*a*b + b**2
    return np.array([f1, f2], dtype = float)
def analytical_jacobian(x):
    a, b = x
    J = np.array([
        [2*a, 3],
        [2*b, 2*a + 2*b]
    ], dtype = float)
    return J

def numerical_jacobian(func, x, h = 1e-5):
    x = np.array(x, dtype = float)
    f0 = np.asarray(func(x), dtype = float)
    m = f0.size
    n = x.size 
    J = np.zeros((m, n))
    for j in range(n):
        x_forward = x.copy()
        x_backward = x.copy()
        x_forward[j] +=h
        x_backward[j] -= h
        f_forward = np.asarray(func(x_forward))
        f_backward = np.asarray(func(x_backward))
        J[:,1] = (
            f_forward - f_backward
        )/ (2*h)
    return J

x = np.array([2.0, 1.0])

J_analytical = analytical_jacobian(x)
J_numerical = numerical_jacobian(f, x)

print("Analytical Jacobian:\n", J_analytical)
print("Numerical Jacobian:\n", J_numerical)

print("Absolute error:\n",
      np.abs(J_analytical - J_numerical))

print("Maximum absolute error:",
      np.max(np.abs(J_analytical - J_numerical)))

#Using sympy 
import sympy as sp
x, y = sp.symbols("x y")
F = sp.Matrix([
    x**2 + 3*y, 
    2*x*y + y**2
])
J = F.jacobian([x, y])
print("Symbolic Jacobian", sp.pprint(J))
print("Jacobian at (2, 1): ")
sp.pprint(J.subs({x: 2, y: 1}))

# Vrying step size and Jacobian 

import numpy as np
import matplotlib.pyplot as plt

x = np.array([2.0, 1.0])

J_true = analytical_jacobian(x)

step_sizes = [10.0**(-i) for i in range(1, 8)]
errors = []

for h in step_sizes:
    J_est = numerical_jacobian(f, x, h)
    error = np.max(np.abs(J_true - J_est))

    errors.append(error)

    print(f"h={h:.0e}, max error={error:.8e}")

plt.figure()
plt.loglog(step_sizes, errors, marker="o")
plt.xlabel("Step size h")
plt.ylabel("Maximum absolute Jacobian error")
plt.title("Numerical Jacobian accuracy")
plt.grid(True)
plt.show()
