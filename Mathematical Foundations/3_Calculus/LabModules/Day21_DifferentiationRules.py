import numpy as np
import sympy as sp

# Analytical differentiation 
def f(x):
    return (x**2 + 3) * np.sin(2*x)

# Numerical differentiation using finite differences
def analytical_derivative(x):
    u = x**2 + 3
    du = 2*x
    v = np.sin(2*x)
    dv = 2*np.cos(2*x)
    return du*v + u*dv

# Numerical derivative using central difference  
def numerical_derivative(func, x, h=1e-5):
    return (func(x+h) - func(x-h)) / (2*h)
#test 
x = 1.2
analytical = analytical_derivative(x)
numerical = numerical_derivative(f, x)

print("Analytical derivative: ", analytical)
print("Numerical derivative: ", numerical)
print("Absolute error: ", abs(analytical - numerical))

#Symbolic verification
xs = sp.symbols('x')
symbolic_function = (xs**2 + 3) * sp.sin(2*xs)
symbolic_derivative = sp.diff(symbolic_function, xs)
print("Symbolic derivative: ")
sp.pprint(symbolic_derivative)
print("symbolic value at x = 1.2: ")
print(float(symbolic_derivative.subs(xs, 1.2)))

